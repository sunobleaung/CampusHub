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
        return self.app.post('/create_account', data=dict(
            username=username,
            password=password,
            account_type=account_type
        ), follow_redirects=True)

    def login(self, username: str, password: str):
        with campus_hub.app.app_context():
            # make sure the username/password is in db to begin with
            db = campus_hub.get_db()
            db.execute("INSERT INTO login (username, password, account_type) VALUES (?, ?, ?)",
                             [username, password, 'student'])
            db.commit()
            return self.app.post('/', data=dict(
                username=username,
                password=password
            ), follow_redirects=True)

    @click.option('--username', default='lorenz')
    def login_then_create_account(self, username: str, password: str, account_type: str):
        with campus_hub.app.app_context():
            # enter login, make sure page loads
            c = self.app.post('/', data=dict(
                username=username,
                password=password
            ), follow_redirects=True)
            self.assertEqual(c.status_code, 200)
            assert b'Don\'t have an account?' in c.data
            # enter create_account page and submit data, thus going back to /
            c1 = self.app.post('/create_account', data=dict(
                username=username,
                password=password,
                account_type=account_type
            ), follow_redirects=True)
            self.assertEqual(c1.status_code, 200)
            # login with created username & password, make sure main page loads
            c2 = self.login(username, password)
            self.assertEqual(c2.status_code, 200)
            click.echo(f'{username} has been logged in.')

    @click.option('--username', default='lorenz')
    def enter_profile(self):
        """Enter profile page."""
        with self.app.session_transaction() as session:
            assert session.get('current_user') is not None
            click.echo(f'{session.get('current_user')} has been logged in.')
        with campus_hub.app.app_context():
            db = campus_hub.get_db()
            cur = db.execute("SELECT username, event_id FROM rsvps WHERE username = (?) AND event_id = (?)",
                                      ['lorenz', '1'])
            rsvps = cur.fetchone()
            return self.app.post('/profile', data=dict(
                rsvps=rsvps
            ), follow_redirects=True)


    def add_event(self):
        pass

    def test_login(self):
        """Test if login page loads"""
        rv = self.app.get('/', data={
            'username': 'lorenz',
            'password': 'hunter'
        })
        self.assertEqual(rv.status_code, 200)
        assert b'Enter Username:' in rv.data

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
        """Test if possible to enter profile page"""
        rv = self.enter_profile()
        assert b'Profile' in rv.data
        assert b'My Interests' in rv.data
        assert b'Saved Events' in rv.data
        assert b'Career' in rv.data
        assert b'Lecture' in rv.data
        assert b'Main' in rv.data

    def test_rso_only(self):
        """Test if only accounts that have the rso tag
        can add an event."""
        # test rso account
        self.login_then_create_account('lorenz', 'hunter', 'rso')
        self.enter_profile()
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
        self.login_then_create_account('su noble', 'aung', 'student')
        self.enter_profile()
        c = self.app.post('/add_event')
        assert c.status_code != 200

    def test_add_preferences(self):
        """Test the ability to add a preference"""
        self.login_then_create_account('rokin', 'prottoy', 'rso')
        self.enter_profile()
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