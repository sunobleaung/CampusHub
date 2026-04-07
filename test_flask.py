import unittest
import os
import app as flaskr
import tempfile

class Tests(unittest.TestCase):
    def setUp(self):
        self.db_fd, flaskr.app.config['DATABASE'] = tempfile.mkstemp()
        flaskr.app.testing = True
        self.app = flaskr.app.test_client()
        with flaskr.app.app_context():
            flaskr.init_db()

    def tearDown(self):
        os.close(self.db_fd)
        os.unlink(flaskr.app.config['DATABASE'])

    def test_login(self):
        rv = self.app.get('/')
        assert b'Enter Username:' in rv.data

    def test_messages(self):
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
        # send a post request to '/profile'.
        rv = self.app.post('/profile')
        assert b'Profile' in rv.data
        assert b'My Interests' in rv.data
        assert b'Saved Events' in rv.data
        assert b'Career' in rv.data
        assert b'Lecture' in rv.data

        rv1 = self.app.post('/profile', data=dict(
            username='su noble',
            id_of_event='2'
        ), follow_redirects=True)
        # assert b'su noble' in rv1.data

        with flaskr.app.app_context():
            db = flaskr.get_db()
            row = db.execute("SELECT username, event_id FROM rsvps WHERE username = 'lorenz'")
#            assert b'1' in row.data

if __name__ == "__main__":
    unittest.main()


    def test_rsvp(self):
        with flaskr.app.app_context():
            db = flaskr.get_db()
            db.execute(
                "INSERT INTO login (username, password, account_type) VALUES (?, ?, ?)",
                ['rokin', flaskr.encryptor('pass123'), 'student']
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