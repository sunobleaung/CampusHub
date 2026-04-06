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
            words='<strong>HTML</strong> allowed here'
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

        with flaskr.app.app_context(self):
            db = flaskr.get_db()
            row = db.execute("SELECT username, id_of_event FROM saved_events WHERE username = 'lorenz'")
#            assert b'1' in row.data

if __name__ == "__main__":
    unittest.main()