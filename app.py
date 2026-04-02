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

# create application
app = Flask(__name__)

# configure session
# Session(app)

# Load default config and override config from an environment variable
app.config.update(dict(
    DATABASE=os.path.join(app.root_path, 'flaskr.db'),
    LOGIN=os.path.join(app.root_path, 'login.db'),
    SECRET_KEY='development key',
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
    if database == '':
        raise TypeError("Missing database argument")

    attr_name = f"sqlite_db_{database}"

    if not hasattr(g, attr_name):
        setattr(g, attr_name, connect_db(database))

    return getattr(g, attr_name)


@app.teardown_appcontext
def close_db(error):
    """Closes the databases again at the end of the request."""
    for database in ('DATABASE', 'LOGIN'):
        attr_name = 'sqlite_db_' + database
        if hasattr(g, attr_name):
            getattr(g, attr_name).close()

#MAIN ROUTES

"""
@app.route('/login', methods=['GET', 'POST'])
def login():
    ldb = get_db('LOGIN')
    ldb.execute('CREATE TABLE IF NOT EXISTS login (username TEXT NOT NULL, password TEXT NOT NULL)')

    ldb.commit()
    # Create the database, get the username, and render the login page
    return render_template('login.html')

@app.route('/verify_login', methods=['POST'])
def verify_login():
    """Handles form submission for login. On success redirect to events, on failure flashes an error"""
    user = request.form['username']
    password = request.form['password']

    ldb = get_db('LOGIN')
    row = ldb.execute(
        'SELECT username FROM login WHERE username = ? AND password = ?', [user, password]).fetchone()

    print(f"row found {row}")
    if row:
        return redirect(url_for('events'))
    else:
        flash('Incorrect username or password')
        return redirect(url_for('login'))


@app.route('/create_account')
def create_account():
    return render_template('create_account.html')


@app.route('/', methods=['GET', 'POST'])
def login():
    # Log in with username and password
    if request.method == 'POST':
        ldb = get_db('LOGIN')
        cur = ldb.execute('SELECT password FROM login WHERE username = (?);', [request.form["username"]])
        matching_password: list = cur.fetchall()
        """
        if len(matching_password) > 1:
            TypeError('There is more than one username for a single password in the database.')
        if matching_password[0] is not request.args.get("password"):
            TypeError('The user entered the wrong password for their login')
        """
        print("case one")
        ldb.execute('INSERT INTO login ("username", "password") VALUES ("rokin", "prottoy");')
        return render_template('main.html', logins=matching_password)
    # Create an account
    if request.args.get('from_create'):
        ldb = get_db('LOGIN')
        cur = ldb.execute('INSERT INTO login ("username", "password") VALUES (?, ?);', [request.args.get("username"), request.args.get("password")])
        login_table = cur.fetchall()
        print("case two")
        return render_template('login.html', logins=login_table)
    print("case three")
    init_db()
    return render_template('login.html', logins=[])

@app.route('/create_account', methods=['POST'])
def create_account():
    ldb = get_db('LOGIN')
    cur = ldb.execute('SELECT * FROM login;')
    login_table = cur.fetchall()
    return render_template('create_account.html', logins=login_table)

@app.route('/main', methods=['GET', 'POST'])
def main():
    db = get_db('DATABASE')
    cur = db.execute('select title, words from entries;')
    entries = cur.fetchall()

    #create page
    return render_template('main.html', entries=entries)

@app.route('/events/add', methods=['GET'])
def add_event_form():
    """Render the form for creating a new event"""
    return render_template('add_event.html')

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