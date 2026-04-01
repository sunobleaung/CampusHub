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

"""
@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        if request.form['username'] != app.config['USERNAME']:
            error = 'Invalid username'
        elif request.form['password'] != app.config['PASSWORD']:
            error = 'Invalid password'
        else:
            session['logged_in'] = True
            flash('You were logged in')
            return redirect(url_for('main'))
    return render_template('login.html', error=error)

@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    flash('You were logged out')
    return redirect(url_for('login'))
"""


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


@app.route('/add', methods=['POST'])
def add_entry():
    db = get_db('DATABASE')
    db.execute('insert into entries (title, words) values (?, ?);',
               [request.form['title'], request.form['words']])
    db.commit()
    flash('New entry was successfully posted')
    return redirect(url_for('main'))
