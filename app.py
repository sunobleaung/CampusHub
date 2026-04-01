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
from flask import Flask, request, g, redirect, url_for, render_template, flash


# create our little application :)
app = Flask(__name__)

# Load default config and override config from an environment variable
app.config.update(dict(
    DATABASE=os.path.join(app.root_path, 'flaskr.db'),
    SECRET_KEY='development key',
))
app.config.from_envvar('FLASKR_SETTINGS', silent=True)

# Load the second database for login
app.config.update(dict(
    LOGIN=os.path.join(app.root_path, 'login.db'),
    SECRET_KEY='login key',
))
app.config.from_envvar('FLASKR_SETTINGS', silent=True)

def connect_db(database: str):
    """Connects to the specific database."""
    if database == '':
        raise TypeError("A database connection was halted due to nonexistent argument")
    rv = sqlite3.connect(app.config[database])
    rv.row_factory = sqlite3.Row
    return rv


def init_db():
    """Initializes both databases"""
    db = get_db('DATABASE')
    with app.open_resource('schema.sql', mode='r') as f:
        db.cursor().executescript(f.read())
    db.commit()
    ldb = get_db('LOGIN')
    with app.open_resource('login.sql', mode='r') as f:
        ldb.cursor().executescript(f.read())
    ldb.commit()


@app.cli.command('initdb')
def initdb_command():
    """Creates the database tables."""
    init_db()
    print('Initialized the database.')


def get_db(database: str):
    """Opens a new database connection if there is none yet for the
    current application context.
    """
    if database == '':
        raise TypeError("A database connection was halted because argument nonexistent.")
    if not hasattr(g, 'sqlite_db'):
        g.sqlite_db = connect_db(database)
    return g.sqlite_db


@app.teardown_appcontext
def close_db(error):
    """Closes the database again at the end of the request."""
    if hasattr(g, 'sqlite_db'):
        g.sqlite_db.close()

@app.route('/', methods=['GET'])
def login():
    ldb = get_db('LOGIN')
    ldb.execute('CREATE TABLE IF NOT EXISTS login (username TEXT NOT NULL, password TEXT NOT NULL)')
    # Add credentials if they made a new account
    if request.args.get('username') and request.args.get('password'):
        username = request.args.get('username')
        password = request.args.get('password')
        ldb.execute('INSERT INTO login VALUES (?, ?)', [username, password])
    # Create the database, get the username, and render the login page
    return render_template('login.html')


@app.route('/create_account')
def create_account():
    return render_template('create_account.html')

@app.route('/verify_account', methods=['POST'])
def verify_account():
    user = request.form['username']
    password = request.form['password']

    # If these meet the requirements, they can be entered in the database
    if len(user) > 5 and len(password) > 5:
        ldb = get_db('LOGIN')
        ldb.execute('INSERT INTO login VALUES (?, ?)', [user, password])
    else:
        flash('Both password and username must be 5 chars long')

    return redirect(url_for('login'))

@app.route('/main', methods=['GET', 'POST'])
def main():
    db = get_db('DATABASE')
    db.execute('CREATE TABLE IF NOT EXISTS entries (title TEXT PRIMARY KEY, words TEXT NOT NULL);')
    cur = db.execute('select title, words from entries')
    entries = cur.fetchall()

    # Perform security measures (make sure they have valid creadentials)
    ldb = get_db('LOGIN')
    ldb.execute('CREATE TABLE IF NOT EXISTS login (username TEXT NOT NULL, password TEXT NOT NULL)')
    user: str = request.form.get('username', '')

    # Check to see if user/pass are in the database
    username = ldb.execute('SELECT username FROM login WHERE username = (?)', [user])
    password = ldb.execute('SELECT password FROM login WHERE username = (?)', [user])
    check_u = username.fetchall()
    check_p = password.fetchall()
    if check_u == '' or check_p == '':
        flash("Password or Username is Incorrect.")

    #create page
    return render_template('main.html', entries=entries)


@app.route('/add', methods=['POST'])
def add_entry():
    db = get_db('DATABASE')
    db.execute('insert into entries (title, words) values (?, ?)',
               [request.form['title'], request.form['words']])
    db.commit()
    flash('New entry was successfully posted')
    return redirect(url_for('main'))

@app.route('/events', methods=['GET'])
def events():
    """Display all upcoming campus events"""
    db = get_db('DATABASE')
    cur = db.execute('''SELECT id, title, description, location, event_date, event_time, category, organizer FROM events
            ORDER BY event_date ASC, event_time ASC''')

    all_events = cur.fetchall()
    return render_template('events.html', events=all_events)

@app.route('/events/add', methods=['GET'])
def add_event_form():
    """Render the form for creating a new event"""
    return render_template('add_event.htmll')

@app.route('/events/add', methods=['POST'])
def add_event():
    """Persist a new event submitted from the add-event form."""
    db = get_db('DATABASE')
    db.execute(
        '''INSERT INTO events (title, description, location,
                               event_date, event_time, category, organizer)
                               VALUES (?, ?, ?, ?, ?, ?, ?)''',
        [
            request.form['title'],
            request.form['description'],
            request.form['location'],
            request.form['event_date'],
            request.form['event_time'],
            request.form['category'],
            request.form['organizer'],
        ]
    )
    db.commit()
    flash('Event successfully added!')
    return redirect(url_for('events'))