import unittest
import os
import app as campus_hub
import tempfile
import click


class Tests(unittest.TestCase):
    def setUp(self):
        self.db_fd, campus_hub.app.config['DATABASE'] = tempfile.mkstemp()
        campus_hub.app.testing = True
        self.app = campus_hub.app.test_client()
        with campus_hub.app.app_context():
            campus_hub.init_db()

    def tearDown(self):
        os.close(self.db_fd)
        os.unlink(campus_hub.app.config['DATABASE'])


    def create_account(self, username: str, password: str, account_type: str):
        """
        Simulate account creation.
        :param username: Used to create account
        :param password: Used to create account
        :param account_type: Used to create account
        :return: a login page, or the page you'd get upon creating an account
        """
        # Begin in /, then move to /create_account.
        c = self.app.post('/create_account')
        self.assertEqual(c.status_code, 200)
        # Enter your credentials.
        with (campus_hub.app.app_context()):
            db = campus_hub.get_db()
            db.execute("INSERT INTO login (username, password, account_type) VALUES (?, ?, ?)",
                       [username, password, account_type])
            db.commit()
            cur = db.execute('SELECT * FROM login')
            # get data out
            login = cur.fetchall()
            username_col = ','.join([row['username'] for row in login])
            login_string = ','.join(['username', username_col])
            password_col = ','.join([row['password'] for row in login])
            login_string = ','.join([login_string, 'password', password_col])
            acc_col = ','.join([row['account_type'] for row in login])
            login_string = ','.join([login_string, 'account_type', acc_col])
            # Submit the form, hence going back to /. Also submit the database
            return self.app.get('/', data=dict(
                username=username,
                password=password,
                account_type=account_type,
                return_string=login_string
            ), follow_redirects=True)


    @click.option('--username', default='User')
    def login(self, client):
        """
        Simulate POST-request based login.
        :return: main page, or result of logging in.
        """
        username = client.request.form['username']
        password = client.request.form['password']
        account_type = client.request.form['account_type']
        # unpack
        assert type(client.request.form['return_string']) is str
        print(f"in login; requests={client.request.form['return_string']}")
        login_string = client.request.form['return_string']
        with campus_hub.app.app_context():
            db = campus_hub.get_db()
            login_list = login_string.split(',')
            usernames = login_list[login_list.index('username'):login_list.index('password')]
            passwords = login_list[login_list.index('password'):login_list.index('account_type')]
            account_types = login_list[login_list.index('account_type'):len(login_list)]
            for i in range(len(usernames)):
                db.execute('INSERT INTO login (username, password, account_type) VALUES (?, ?, ?)',
                            [usernames[i], passwords[i], account_types[i]])
                db.commit()
            cur = db.execute('SELECT * FROM login')
            login = cur.fetchall()
            assert login is not None
            assert client.request.path == '/'
            # pack up
            username_col = ','.join([row['username'] for row in login])
            login_string = ','.join(['username', username_col])
            password_col = ','.join([row['password'] for row in login])
            login_string = ','.join([login_string, 'password', password_col])
            acc_col = ','.join([row['account_type'] for row in login])
            login_string = ','.join([login_string, 'account_type', acc_col])
        # create the context; we already have an account here.
        c = self.create_account(username, password, account_type)
        self.assertEqual(c.status_code, 200)
        # Enter username and password from login.
        # Submit the form, thus taking us to /main.
        click.echo(f'{username} has logged in.')
        return self.app.post('/main', data=dict(
            username=username,
            password=password,
            return_string=login_string
        ), follow_redirects=True)

    @click.option('--username', default='lorenz')
    def enter_profile(self, client):
        """
        Enter profile page.
        :param client: A main page. Requisite for entering the profile page
        :return: profile page
        """
        username = client.request.form['username']
        # unpack
        login_string = client.request.form['return_string']
        with campus_hub.app.app_context():
            db = campus_hub.get_db()
            login_list = login_string.split(',')
            usernames = login_list[login_list.index('username'):login_list.index('password')]
            passwords = login_list[login_list.index('password'):login_list.index('account_type')]
            account_types = login_list[login_list.index('account_type'):len(login_list)]
            for i in range(len(usernames)):
                db.execute('INSERT INTO login (username, password, account_type) VALUES (?, ?, ?)',
                            [usernames[i], passwords[i], account_types[i]])
                db.commit()
            # create the context.
            assert client.request.path == '/main'
            db = campus_hub.get_db()
            cur_saved = db.execute('SELECT username, event_id FROM rsvps')
            cur_ids = db.execute('SELECT event_id FROM rsvps WHERE username = (?)', [username])
            rsvps: list[list[str]] = cur_saved.fetchall()
            event_ids: list[int] = cur_ids.fetchall()
            # pack up
            username_col = ','.join([row['username'] for row in rsvps])
            rsvps_string = ','.join(['username', username_col])
            event_id_col = ','.join([row['event_id'] for row in rsvps])
            rsvps_string = ','.join([rsvps_string, 'password', event_id_col])

            ids_col = ','.join([row['event_id'] for row in event_ids])
            ids_string = ','.join(['event_id', ids_col])
            # From main page, click on the profile tab.
            click.echo(f'{username} has entered the profile page.')
            return self.app.post('/profile', data=dict(
                rsvps=rsvps,
                event_ids=event_ids,
                return_string=rsvps_string,
                return_string1=ids_string
            ), follow_redirects=True)

    def add_event(self):
        pass

    def test_login(self):
        """Test if login page loads and if it can get to main"""
        c = self.create_account('lorenz', 'hunter', 'rso')
        self.assertEqual(c.status_code, 200)
        assert b'Enter Username:' in c.data
        c_login = self.login(c)
        self.assertEqual(c_login.status_code, 200)
        assert b'CampusHub:' in c_login.data

    def test_session(self):
        """Test if username in session"""
        with self.app.session_transaction() as session:
            session['username'] = 'arbitrary'

    def test_messages(self):
        """Test if possible to add an event"""
        rv = self.app.post('/add_event', data=dict(
            title='<Hello>',
            description='<strong>HTML</strong> allowed here',
            location='Test Location',
            event_date='2026-04-06',
            event_time='12:00',
            category='General',
            organizer='Test Organizer'
        ), follow_redirects=True)

        assert b'No events here so far' not in rv.data
        assert b'&lt;Hello&gt;' in rv.data
        assert b'<strong>HTML</strong> allowed here' in rv.data

    def test_profile(self):
        """Test profile page."""
        c = self.create_account('lorenz', 'hunter', 'rso')
        c_login = self.login(c)
        c_profile = self.enter_profile(c_login)
        assert c_profile.request.form['rsvps'] is not None
        assert c_profile.request.form['event_ids'] is not None
        assert b'Profile' in c_profile.data
        assert b'My Interests' in c_profile.data
        assert b'Saved Events' in c_profile.data
        assert b'Career' in c_profile.data
        assert b'Lecture' in c_profile.data
        assert b'Main' in c_profile.data

    def test_rso_only(self):
        """Test if only accounts that have the rso tag
        can add an event."""
        # test rso account
        c = self.create_account('lorenz', 'hunter', 'rso')
        c_login = self.login(c)
        assert c_login.request.form['username'] is not None
        assert c_login.request.form['password'] is not None
        c = self.app.post('/add_event', data=dict(
            title='<Hello>',
            description='<strong>HTML</strong> allowed here',
            location='Test Location',
            event_date='2026-04-06',
            event_time='12:00',
            category='General',
            organizer='Test Organizer'
        ), follow_redirects=True)
        assert c.status_code == 200

        # test student account
        c = self.create_account('su noble', 'aung', 'student')
        c_login = self.login(c)
        c_profile = self.enter_profile(c_login)
        assert c_profile.request.form['rsvps'] is not None
        assert c_profile.request.form['event_ids'] is not None
        c = self.app.post('/add_event')
        assert c.status_code != 200

    def test_add_preferences(self):
        """Test the ability to add a preference"""
        # create context
        c = self.create_account('rokin', 'prottoy', 'student')
        c_login = self.login(c)
        assert c_login.request.form['username'] is not None
        assert c_login.request.form['password'] is not None
        c = self.app.get('/add_preference', data=dict(
            preference="lecture"
        ), follow_redirects=True)
        assert c.status_code == 200
        # is it in the database?
        with campus_hub.app.app_context():
            db = campus_hub.get_db()
            cur = db.execute('SELECT * FROM preferences WHERE username = (?) AND preference = (?)',
                             ['rokin', 'lecture'])
            row: list = cur.fetchone()
            assert len(row) > 0

if __name__ == "__main__":
    unittest.main()

    def test_rsvp(self):
        with campus_hub.app.app_context():
            db = campus_hub.get_db()
            db.execute(
                "INSERT INTO login (username, password, account_type) VALUES (?, ?, ?)",
                ['rokin', campus_hub.encryptor('pass123'), 'student']
            )
            db.execute(
                "INSERT INTO events (title, description, location, event_date, event_time, category, organizer) VALUES (?, ?, ?, ?, ?, ?, ?)",
                ['Test Event', 'descr', 'YoungMain', '2026-04-09', '18:00', 'General', 'Club']
            )
            db.commit()

        with self.app.session_transaction() as sess:
            sess['username'] = 'rokin'

        rv = self.app.post('/rsvp/1', follow_redirects=True)
        assert b'RSVP successful.' in rv.data