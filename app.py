# -*- coding: utf-8 -*-
"""
    Flaskr
    ~~~~~~

    A microblog example application written as Flask tutorial with
    Flask and sqlite3.

    :copyright: (c) 2015 by Armin Ronacher.
    :license: BSD, see LICENSE for more details.
"""

import os
from sqlite3 import dbapi2 as sqlite3
from flask import Flask, request, g, redirect, url_for, render_template, flash, session
from datetime import date
# from flask_session import Session

# create application
app = Flask(__name__)

# configure session
# app.config['SESSION_PERMANENT'] = False
# app.config['SESSION_TYPE'] = 'filesystem'
# Session(app)

# Load default config and override config from an environment variable
app.config.update(dict(
    DATABASE=os.path.join(app.root_path, 'main.db'),
    SECRET_KEY='development key',
))
app.config.from_envvar('FLASKR_SETTINGS', silent=True)

def connect_db():
    """Connects to the specific database."""
    rv = sqlite3.connect(app.config['DATABASE'])
    rv.row_factory = sqlite3.Row
    return rv


def init_db():
    """Initializes the database"""
    db = get_db()
    with app.open_resource('main.sql', mode='r') as f:
        db.cursor().executescript(f.read())
    db.commit()

@app.cli.command('initdb')
def initdb_command():
    """Creates the database tables."""
    init_db()
    print('Initialized the database.')


def get_db():
    """Opens a new  connection if there is none yet for the
    current application context.
    """
    if not hasattr(g, 'sqlite_db'):
        g.sqlite_db = connect_db()
    return g.sqlite_db


@app.teardown_appcontext
def close_db(error):
    """Closes the database again at the end of the request."""
    if hasattr(g, 'sqlite_db'):
        g.sqlite_db.close()


@app.route('/', methods=['GET', 'POST'])
def login():
    """
    Login page and account creation handler.
    """

    # Handle account creation submitted from create_account.html
    if request.method == 'POST' and request.form.get('from_create'):
        db = get_db()
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        account_type = request.form.get('acc_option', 'student')

        if not username or not password:
            flash('Username and password are required.')
            return render_template('create_account.html')

        existing = db.execute(
            'SELECT id FROM login WHERE username = ?;',
            [username]
        ).fetchone()

        if existing is not None:
            flash('Username already exists.')
            return render_template('create_account.html')

        encrypted = encryptor(password)
        db.execute(
            'INSERT INTO login (username, password, account_type) VALUES (?, ?, ?);',
            [username, encrypted, account_type]
        )
        db.commit()

        flash(f'Account created as {account_type}. Please sign in.')

        return redirect(url_for('login'))

    # Handle normal login
    if request.method == 'POST':
        db = get_db()
        cur = db.execute(
            'SELECT password, account_type FROM login WHERE username = ?;',
            [request.form['username']]
        )
        row = cur.fetchone()

        if row is None:
            flash('Create an account to login.')
            return redirect(url_for('login'))

        if decryptor(row['password']) != request.form['password']:
            flash('Incorrect Password.')
            return render_template('login.html')

        session['username'] = request.form['username']
        session['account_type'] = row['account_type']
        return redirect(url_for('main'))

    return render_template('login.html')


@app.route('/create_account', methods=['POST'])
def create_account():
    """Create an account. Only available from /login"""
    db = get_db()
    cur = db.execute('SELECT * FROM login;')
    logins = cur.fetchall()
    return render_template('create_account.html', logins=logins)

@app.route('/main', methods=['GET', 'POST'])
def main():
    """The main page. Root of the program
    """
    if 'username' not in session:
        flash('Please sign in first.')
        return redirect(url_for('login'))

    db = get_db()

    selected_category = request.args.get('category', 'All')

    if selected_category == 'All':
        cur = db.execute(
            'SELECT id, title, description, location, event_date, event_time, category, organizer, image '
            'FROM events ORDER BY event_date ASC;'
        )
    else:
        cur = db.execute(
            'SELECT id, title, description, location, event_date, event_time, category, organizer, image '
            'FROM events WHERE lower(category) = lower(?) ORDER BY event_date ASC;',
            [selected_category]
        )

    events = cur.fetchall()

    user_rsvps = set()
    # Load current user's RSVP ids so templates can show RSVP state
    if 'username' in session:
        cur2 = db.execute(
            'SELECT event_id FROM rsvps WHERE username = ?;',
            [session['username']]
        )
        rows = cur2.fetchall()
        user_rsvps = {row['event_id'] for row in rows}

    return render_template('main.html', events=events, user_rsvps=user_rsvps, selected_category=selected_category)

@app.route('/add_event', methods=['GET', 'POST'])
def add_event():
    """Add an event to the event register.
    These appear in /main and /profile."""
    if 'username' not in session:
        flash('Please sign in first.')
        return redirect(url_for('login'))

    if session.get('account_type') != 'rso':
        flash('Only RSO account can add events')
        return redirect(url_for('main'))

    if request.method == 'POST':

        db = get_db()

        event_date = request.form.get('event_date', '')

        if event_date and event_date < str(date.today()):
            flash('Event date cannot be in the past.')
            return render_template('add_event.html')

        description = request.form.get('description', '')

        if len(description) > 300:
            flash('Description must be 300 characters or fewer.')
            return render_template('add_event.html')

        db.execute(
            'INSERT INTO events (title, description, location, event_date, event_time, category, organizer, created_by, image) '
            'VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?);',
            [
                request.form['title'],
                description,
                request.form.get('location', ''),
                event_date,
                request.form.get('event_time', ''),
                request.form.get('category', 'General'),
                request.form.get('organizer', ''),
                session['username'],
                'default_event.png'  # fake image
            ]

        )

        db.commit()
        flash('New event was successfully posted!')
        return redirect(url_for('main'))
    # GET – show the empty form
    return render_template('add_event.html')

@app.route('/main/<int:event_id>')
def event_detail(event_id):
    if 'username' not in session:
        flash('Please sign in first.')
        return redirect(url_for('login'))

    db = get_db()
    cur = db.execute(
        'SELECT id, title, description, location, event_date, event_time, category, organizer, created_by, image '
        'FROM events WHERE id = ?;',
        [event_id]
    )
    event = cur.fetchone()
    rsvp_count = db.execute('SELECT COUNT(*) as count FROM rsvps WHERE event_id = ?;', [event_id]).fetchone()['count']

    user_rsvps = set()
    # Show whether the logged-in user already RSVPed this event
    if 'username' in session:
        cur2 = db.execute(
            'SELECT event_id FROM rsvps WHERE username = ?;',
            [session['username']]
        )
        rows = cur2.fetchall()
        user_rsvps = {row['event_id'] for row in rows}


    return render_template('event_detail.html', event=event, user_rsvps=user_rsvps, rsvp_count=rsvp_count)

@app.route('/rsvp/<int:event_id>', methods=['POST'])
def rsvp(event_id):
    if 'username' not in session:
        flash('You must be logged in to RSVP.')
        return redirect(url_for('login'))

    db = get_db()

    try:
        db.execute(
            'INSERT INTO rsvps (username, event_id) VALUES (?, ?);',
            [session['username'], event_id]
        )
        db.commit()
        flash('RSVP successful.')
    except sqlite3.IntegrityError:
        flash('You already RSVPed to this event.')

    return redirect(url_for('main'))


@app.route('/profile', methods=['GET', 'POST'])
def profile():
    """
    Display current user's RSVPed events and profile preferences.
    """
    if 'username' not in session:
        flash('Please sign in first.')
        return redirect(url_for('login'))

    db = get_db()

    # Load actual event rows for the current user's RSVPs
    cur = db.execute('''
        SELECT events.id, events.title, events.description, events.location, events.event_date, events.event_time, events.category
        FROM events
        JOIN rsvps ON events.id = rsvps.event_id
        WHERE rsvps.username = ?
        ORDER BY events.event_date ASC;
    ''', [session['username']])
    saved_events = cur.fetchall()

    return render_template('profile_layout.html', saved_events=saved_events)

@app.route('/add_preferences', methods=['GET'])
def add_preferences():
    """Enables the user to select their preferences and add to a database."""
    # Insert preference into database, return to profile_layout.

    if 'username' not in session:
        flash('Please sign in first.')
        return redirect(url_for('login'))

    db = get_db()

    preference = request.args.get('preference')

    # Check if preference already exists for this user
    existing = db.execute(
        'SELECT * FROM preferences WHERE username = ? AND preference = ?',
        [session['username'], preference]
    ).fetchone()

    # Only insert if it doesn't already exist
    if existing is None:
        db.execute(
            "INSERT INTO preferences (username, preference) VALUES (?, ?)",
            [session['username'], preference]
        )
        db.commit()

    return redirect(url_for('profile'))


def encryptor(password: str) -> str:
    "Encrypt a string."
    l: list = list(password)
    i: int = 0
    for char in l:
        a: int = ord(char)
        a += 5
        new: str = chr(a)
        l[i] = new
        i += 1
    ret: str = ""
    for char in l:
        ret = ret + char
    return ret

def decryptor(password: str) -> str:
    "Decrypt a string."
    l: list = list(password)
    i: int = 0
    for char in l:
        a: int = ord(char)
        a -= 5
        new: str = chr(a)
        l[i] = new
        i += 1
    ret: str = ""
    for char in l:
        ret = ret + char
    return ret

@app.route('/logout', methods=['POST'])
def logout():
    """Clear session and return to login page."""
    session.clear()
    flash('Logged out successfully.')
    return redirect(url_for('login'))

@app.route('/unrsvp/<int:event_id>', methods=['POST'])
def unrsvp(event_id):
    """Remove the current user's RSVP for an event."""
    if 'username' not in session:
        flash('You must be logged in to update RSVP.')
        return redirect(url_for('login'))

    db = get_db()
    db.execute(
        'DELETE FROM rsvps WHERE username = ? AND event_id = ?;',
        [session['username'], event_id]
    )
    db.commit()
    flash('RSVP removed.')
    return redirect(url_for('main'))

@app.route('/edit_event/<int:event_id>', methods=['GET', 'POST'])
def edit_event(event_id):
    if 'username' not in session:
        flash('You must be logged in to update RSVP.')
        return redirect(url_for('login'))

    if session.get('account_type') != 'rso':
        flash('Only RSO accounts can edit events.')
        return redirect(url_for('main'))

    db = get_db()
    event = db.execute('SELECT * FROM events WHERE id = ?;', [event_id]).fetchone()

    if event is None:
        flash('Event not found.')
        return redirect(url_for('main'))

    if event['created_by'] != session.get('username'):
        flash('You can only edit events you created.')
        return redirect(url_for('main'))

    if request.method == 'POST':

        description = request.form.get('description', '')

        if len(description) > 300:
            flash('Description must be 300 characters or fewer.')
            return render_template('edit_event.html', event=event)

        db.execute(
            '''UPDATE events
               SET title=?, description=?, location=?, event_date=?, event_time=?, category=?, organizer=?
               WHERE id=?;''',
            [
                request.form['title'],
                description,
                request.form.get('location', ''),
                request.form.get('event_date', ''),
                request.form.get('event_time', ''),
                request.form.get('category', 'General'),
                request.form.get('organizer', event['organizer']),
                event_id,
            ]
        )
        db.commit()
        flash('Event updated successfully.')
        return redirect(url_for('event_detail', event_id=event_id))

    return render_template('edit_event.html', event=event)


@app.route('/delete_event/<int:event_id>', methods=['POST'])
def delete_event(event_id):
    if 'username' not in session:
        flash('You must be logged in to update RSVP.')
        return redirect(url_for('login'))

    if session.get('account_type') != 'rso':
        flash('Only RSO accounts can delete events.')
        return redirect(url_for('main'))

    db = get_db()
    event = db.execute('SELECT * FROM events WHERE id = ?;', [event_id]).fetchone()

    if event is None:
        flash('Event not found.')
        return redirect(url_for('main'))

    if event['created_by'] != session.get('username'):
        flash('You can only delete events you created.')
        return redirect(url_for('main'))

    db.execute('DELETE FROM rsvps WHERE event_id = ?;', [event_id])
    db.execute('DELETE FROM events WHERE id = ?;', [event_id])
    db.commit()
    flash('Event deleted.')
    return redirect(url_for('main'))