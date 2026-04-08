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
from flask_session import Session

# create application
app = Flask(__name__)

# configure session
app.config['SESSION_PERMANENT'] = False
app.config['SESSION_TYPE'] = 'filesystem'
Session(app)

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
    Login to main page
    :return:
    """
    # If the database hasn't been initialized, do so
    with get_db() as test:
        try:
            test.execute('SELECT * FROM login')
        except sqlite3.OperationalError:
            init_db()
    # Log in with username and password
    if request.method == 'POST':
        db = get_db()
        cur = db.execute('SELECT password, account_type FROM login WHERE username = (?);', [request.form["username"]])
        logins: list = cur.fetchall()
        passwords = [row["password"] for row in logins]
        if len(passwords) == 0:
            flash("Create an account to login.")
            return redirect(url_for('login'))
        if decryptor(passwords[0]) != request.form["password"]:
            flash("Incorrect Password.")
            return render_template('login.html')
        session['current_user'] = request.form['username']
        return render_template('main.html', logins=logins)
    # Create an account
    if request.args.get('from_create'):
        db = get_db()
        encrypted: str = encryptor(request.args.get("password"))
        cur = db.execute('INSERT INTO login ("username", "password", "account_type") VALUES (?, ?, ?);',
                         [request.args.get("username"), encrypted, request.args.get("acc_option")])
        logins = cur.fetchall()
        db.commit()
        return render_template('login.html', logins=logins)
    # render page for first time
    return render_template('login.html', logins=[])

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
    db = get_db()

    selected_category = request.args.get('category', 'all')

    if selected_category == 'All':
        cur = db.execute(
            'SELECT id, title, description, location, event_date, event_time, category, organizer '
            'FROM events ORDER BY event_date ASC;'
        )
    else:
        cur = db.execute(
            'SELECT id, title, description, location, event_date, event_time, category, organizer '
            'FROM events WHERE lower(category) = lower(?) ORDER BY event_date ASC;',
            [selected_category]
        )

    events = cur.fetchall()

    user_rsvps = set()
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
    if session.get('account_type') != 'rso':
        flash('Only RSO account can add events')
        return redirect(url_for('main'))

    if request.method == 'POST':
        db = get_db()
        db.execute(
            'INSERT INTO events (title, description, location, event_date, event_time, category, organizer) '
            'VALUES (?, ?, ?, ?, ?, ?, ?);',
            [
                request.form['title'],
                request.form.get('description', ''),
                request.form.get('location', ''),
                request.form.get('event_date', ''),
                request.form.get('event_time', ''),
                request.form.get('category', 'General'),
                request.form.get('organizer', ''),
            ]
        )
        db.commit()
        flash('New event was successfully posted!')
        return redirect(url_for('main'))
    # GET – show the empty form
    return render_template('add_event.html')

@app.route('/main/<int:event_id>')
def event_detail(event_id):
    db = get_db()
    cur = db.execute(
        'SELECT id, title, description, location, event_date, event_time, category, organizer '
        'FROM events WHERE id = ?;',
        [event_id]
    )
    event = cur.fetchone()
    rsvp_count = db.execute('SELECT COUNT(*) as count FROM rsvps WHERE event_id = ?;', [event_id]).fetchone()['count']

    user_rsvps = set()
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


@app.route('/profile', methods=['POST'])
def profile():
    """
    Display the user's rsvp'ed events, preferences, and user image.
    :return:
    """
    # if correct table hasn't been created, do so.
    with get_db() as test:
        try:
            test.execute('SELECT * FROM rsvps')
        except sqlite3.OperationalError:
            test.execute('create table rsvps ( username text not null, event_id integer not null );')

    db = get_db()
    cur_saved = db.execute('SELECT username, event_id FROM rsvps')
    db.commit()
    rsvps = cur_saved.fetchall()
    # get the events which are associated with the current user
    usernames: list[str] = [row['username'] for row in rsvps]
    events: list[int] = [row['event_id'] for row in rsvps]
    combinations: dict = {}
    for i in range(len(usernames)):
        combinations[usernames[i]] = events[i]
    event_ids: list[int] = []
    for key in list(combinations):
        if combinations.get('username') == session['username']:
            event_ids.append(combinations[key])
    return render_template('profile_layout.html', rsvps=rsvps, event_ids=event_ids)

@app.route('/add_preferences', methods=['GET'])
def add_preferences():
    """Enables the user to select their preferences and add to a database."""
    # if correct table hasn't been created, do so.
    with get_db() as test:
        try:
            test.execute('SELECT * FROM preferences')
        except sqlite3.OperationalError:
            test.execute('create table preferences ( username text not null, preference text not null );')
    # Insert preference into database, return to profile_layout.
    db = get_db()
    db.execute("INSERT INTO preferences (username, preference) VALUES (?, ?)",
               [session['current_user'] ,request.args.get('preference')])
    db.commit()
    return redirect(url_for('profile_layout.html'))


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

