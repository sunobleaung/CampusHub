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
# from flask_session import Session
from datetime import date
from werkzeug.security import check_password_hash, generate_password_hash
from werkzeug.utils import secure_filename

UPLOAD_FOLDER = './static/images'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}
EVENT_CATEGORIES = {
    'General',
    'Academic',
    'Social',
    'Sports',
    'Career',
    'Arts & Culture',
    'Health & Wellness',
    'Club',
}
PREFERENCE_VALUES = {
    'academic',
    'social',
    'sports',
    'career',
    'arts&culture',
    'health&wellness',
    'club',
}



# create application
app = Flask(__name__)

# Load default config and override config from an environment variable
app.config.update(dict(
    DATABASE=os.path.join(app.root_path, 'main.db'),
    SECRET_KEY=os.environ.get('SECRET_KEY', os.urandom(32)),
    UPLOAD_FOLDER=UPLOAD_FOLDER,
    SESSION_FILE_DIR=os.path.join(app.instance_path, 'flask_session'),
    SESSION_PERMANENT=False,
    SESSION_TYPE='filesystem',
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE='Lax',
    SESSION_COOKIE_SECURE=os.environ.get('FLASK_ENV') == 'production',
))
# app.config.from_envvar('FLASKR_SETTINGS', silent=True)
# os.makedirs(app.config['SESSION_FILE_DIR'], exist_ok=True)
# Session(app)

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

        db.execute(
            'INSERT INTO login (username, password, account_type) VALUES (?, ?, ?);',
            [username, generate_password_hash(password), account_type]
        )
        db.commit()

        flash(f'Account created as {account_type}. Please sign in.')

        return redirect(url_for('login'))

    # Handle normal login
    if request.method == 'POST':
        db = get_db()
        username = request.form['username']
        password = request.form['password']
        cur = db.execute(
            'SELECT password, account_type FROM login WHERE username = ?;',
            [username]
        )
        row = cur.fetchone()

        if row is None:
            flash('Create an account to login.')
            return redirect(url_for('login'))

        if not password_matches(row['password'], password):
            flash('Incorrect Password.')
            return render_template('login.html')

        if is_legacy_password(row['password']):
            db.execute(
                'UPDATE login SET password = ? WHERE username = ?;',
                [generate_password_hash(password), username]
            )
            db.commit()

        session['username'] = username
        session['account_type'] = row['account_type']
        return redirect(url_for('main'))

    return render_template('login.html')


@app.route('/create_account', methods=['POST'])
def create_account():
    """Create an account. Only available from /login"""
    return render_template('create_account.html')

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
        description = request.form.get('description', '')
        category = request.form.get('category', 'General')

        if event_date and event_date < str(date.today()):
            flash('Event date cannot be in the past.')
            return render_template('add_event.html', today=date.today())

        if len(description) > 300:
            flash('Description must be 300 characters or fewer.')
            return render_template('add_event.html', today=date.today())

        if category not in EVENT_CATEGORIES:
            flash('Invalid event category.')
            return render_template('add_event.html', today=date.today())

        db.execute(
            'INSERT INTO events (title, description, location, event_date, event_time, category, organizer, created_by, image) '
            'VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?);',
            [
                request.form['title'],
                description,
                request.form.get('location', ''),
                event_date,
                request.form.get('event_time', ''),
                category,
                request.form.get('organizer', ''),
                session['username'],
                'default_event.png',
            ]
        )
        db.commit()
        flash('New event was successfully posted!')
        return redirect(url_for('main'))
    # GET – show the empty form
    return render_template('add_event.html', today=date.today())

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
    if event is None:
        flash('Event not found.')
        return redirect(url_for('main'))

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
    rsvps = cur.fetchall()

    # Log which buttons the user has pressed.
    cur = db.execute('SELECT preference FROM preferences WHERE username = (?)', [session['username']])
    preferences = cur.fetchall()
    preferences: list = [row['preference'] for row in preferences]
    pressed: dict = {'academic': False,
                     'social': False,
                     'sports': False,
                     'career': False,
                     'arts&culture': False,
                     'health&wellness': False,
                     'club': False
                     }
    for button in preferences:
        if button in pressed:
            pressed[button] = True
    return render_template('profile_layout.html', rsvps=rsvps, image=get_image(), pressed=pressed)

@app.route('/profile/add_preferences', methods=['POST'])
def add_preferences():
    """Enables the user to select their preferences and add to a database."""
    if 'username' not in session:
        flash('Please sign in first.')
        return redirect(url_for('login'))

    preference = request.values.get('preference')
    if preference not in PREFERENCE_VALUES:
        flash('Invalid preference.')
        return redirect(url_for('profile'))

    db = get_db()
    try:
        db.execute(
            "INSERT INTO preferences (username, preference) VALUES (?, ?)",
            [session['username'], preference]
        )
        db.commit()
    except sqlite3.IntegrityError:
        pass

    return redirect(url_for('profile'))


@app.route('/profile/subtract_preferences', methods=['POST'])
def subtract_preferences():
    """The user should be able to remove a preference. Here it is."""
    if 'username' not in session:
        flash('Please sign in first.')
        return redirect(url_for('login'))

    preference = request.values.get('preference')
    if preference not in PREFERENCE_VALUES:
        flash('Invalid preference.')
        return redirect(url_for('profile'))

    db = get_db()
    db.execute('DELETE FROM preferences WHERE username = (?) AND preference = (?)',
               [session['username'], preference])
    db.commit()
    return redirect(url_for('profile'))


def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/upload_image', methods=['GET', 'POST'])
def upload_image():
    if 'username' not in session:
        flash('Please sign in first.')
        return redirect(url_for('login'))

    if request.method == 'POST':
        # check if the post request has the file part
        if 'image' not in request.files:
            flash('No file part')
            return redirect(request.url)
        file = request.files['image']
        # If the user does not select a file, the browser submits an
        # empty file without a filename.
        if file.filename == '':
            flash('No selected file')
            return redirect(request.url)
        if file and allowed_file(file.filename):
            extension = file.filename.rsplit('.', 1)[1].lower()
            filename = secure_filename(session['username'] + '.' + extension)
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            return redirect(url_for('profile'))
    return '''
    <!doctype html>
    <title>Upload new File</title>
    <h1>Upload new File</h1>
    <form action=profile method=post enctype=multipart/form-data>
      <input type=file name=file>
      <input type=submit value=Upload>
    </form>
    '''

def get_image():
    extensions: list = ['.png', '.jpg', '.jpeg']
    for file in os.listdir('./static/images/'):
        if session['username'] + extensions[0] == file:
            return './static/images/' + file
        elif session['username'] + extensions[1] == file:
            return './static/images/' + file
        elif session['username'] + extensions[2] == file:
            return './static/images/' + file
    return '/static/images/default_user.png'


def is_legacy_password(stored_password: str) -> bool:
    return not (
        stored_password.startswith('scrypt:')
        or stored_password.startswith('pbkdf2:')
    )


def password_matches(stored_password: str, password: str) -> bool:
    if is_legacy_password(stored_password):
        return decryptor(stored_password) == password
    return check_password_hash(stored_password, password)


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
        flash('Please sign in first.')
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
        event_date = request.form.get('event_date', '')
        description = request.form.get('description', '')
        category = request.form.get('category', 'General')

        if event_date and event_date < str(date.today()):
            flash('Event date cannot be in the past.')
            return render_template('edit_event.html', event=event, today=date.today())

        if len(description) > 300:
            flash('Description must be 300 characters or fewer.')
            return render_template('edit_event.html', event=event, today=date.today())

        if category not in EVENT_CATEGORIES:
            flash('Invalid event category.')
            return render_template('edit_event.html', event=event, today=date.today())

        db.execute(
            '''UPDATE events
               SET title = ?, description = ?, location = ?, event_date = ?,
                   event_time = ?, category = ?, organizer = ?
               WHERE id = ?;''',
            [
                request.form['title'],
                description,
                request.form.get('location', ''),
                event_date,
                request.form.get('event_time', ''),
                category,
                request.form.get('organizer', event['organizer']),
                event_id,
            ]
        )
        db.commit()
        flash('Event updated successfully.')
        return redirect(url_for('event_detail', event_id=event_id))

    return render_template('edit_event.html', event=event, today=date.today())


@app.route('/delete_event/<int:event_id>', methods=['POST'])
def delete_event(event_id):
    if 'username' not in session:
        flash('Please sign in first.')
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

# Citations: https://medium.com/innovation-incubator/flask-before-and-after-request-decorators-e639b06c2128
@app.before_request
def delete_past_events():
    db = get_db()
    db.execute(
        "DELETE FROM rsvps WHERE event_id IN"
        "(SELECT id FROM events WHERE event_date < date('now'));"
    )
    db.execute("DELETE FROM events WHERE event_date < date('now');")
    db.commit()