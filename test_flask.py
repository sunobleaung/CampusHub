import unittest
import os
import app as campus_hub
import tempfile

"""client testing"""
def test_index(self):
    # set up client, test it
    c = campus_hub.app.test_client()
    # send a request to index page
    response = c.get('/')
    self.assertEqual(response.status_code, 200)

"""Normal tests"""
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

    def enter_profile(self):
        with campus_hub.app.app_context():
            db = campus_hub.get_db()
            cur = db.execute("SELECT username, id_of_event FROM saved_events WHERE username = (?) AND id_of_event = (?)",
                                      ['lorenz', '1'])
            saved_events = cur.fetchone()
            return self.app.post('/profile', data=dict(
                saved_events=saved_events
            ), follow_redirects=True)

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

    def test_profile_buttons(self):
        self.create_account('lorenz', 'hunter', 'student')
        rv = self.login('lorenz', 'hunter')
        assert b'Enter Username:' in rv.data
        rv1 = self.enter_profile()
        assert b'Profile' in rv1.data

if __name__ == "__main__":
    unittest.main()