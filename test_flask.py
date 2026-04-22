import unittest
import os
import app as campus_hub
import tempfile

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

    def create_user(self, username, password, account_type):
        with campus_hub.app.app_context():
            db = campus_hub.get_db()
            db.execute(
                'INSERT INTO login (username, password, account_type) VALUES (?, ?, ?)',
                [username, campus_hub.encryptor(password), account_type]
            )
            db.commit()

    def login_user(self, username, password):
        return self.app.post('/', data=dict(
            username=username,
            password=password
        ), follow_redirects=True)

    def create_event(self):
        with campus_hub.app.app_context():
            db = campus_hub.get_db()
            db.execute(
                '''INSERT INTO events
                (title, description, location, event_date, event_time, category, organizer, created_by)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)''',
                ['Test Event', '<strong>HTML</strong> allowed here', 'Test Location',
                 '2099-04-06', '12:00', 'General', 'Test Organizer', 'rokin']
            )
            db.commit()

    def test_login_page_loads(self):
        rv = self.app.get('/')
        assert b'Enter Username' in rv.data

    def test_login_success(self):
        self.create_user('rokin', 'pass123', 'student')
        rv = self.login_user('rokin', 'pass123')
        assert b'Campus Events' in rv.data

    def test_add_event_rso_only(self):
        self.create_user('lorenz', 'hunter', 'rso')
        self.login_user('lorenz', 'hunter')

        rv = self.app.post('/add_event', data=dict(
            title='<Hello>',
            description='<strong>HTML</strong> allowed here',
            location='Test Location',
            event_date='2099-04-06',
            event_time='12:00',
            category='General',
            organizer='Test Organizer'
        ), follow_redirects=True)

        assert b'&lt;Hello&gt;' in rv.data
        assert b'&lt;strong&gt;HTML&lt;/strong&gt; allowed here' in rv.data

    def test_profile_page(self):
        self.create_user('rokin', 'pass123', 'student')
        self.login_user('rokin', 'pass123')
        rv = self.app.get('/profile', follow_redirects=True)
        assert b'Profile' in rv.data
        assert b'My Interests' in rv.data
        assert b'Saved Events' in rv.data

    def test_rsvp(self):
        self.create_user('rokin', 'pass123', 'student')
        self.login_user('rokin', 'pass123')
        self.create_event()

        rv = self.app.post('/rsvp/1', follow_redirects=True)
        assert b'RSVP successful.' in rv.data

    def test_unrsvp(self):
        self.create_user('rokin', 'pass123', 'student')
        self.login_user('rokin', 'pass123')
        self.create_event()

        self.app.post('/rsvp/1', follow_redirects=True)
        rv = self.app.post('/unrsvp/1', follow_redirects=True)
        assert b'RSVP removed.' in rv.data

    def test_add_preference(self):
        self.create_user('rokin', 'pass123', 'student')
        self.login_user('rokin', 'pass123')

        rv = self.app.post('/profile/add_preferences', data=dict(
            preference='academic'
        ), follow_redirects=True)

        assert rv.status_code == 200

        with campus_hub.app.app_context():
            db = campus_hub.get_db()
            row = db.execute(
                'SELECT * FROM preferences WHERE username = ? AND preference = ?',
                ['rokin', 'academic']
            ).fetchone()
            assert row is not None

    def test_subtract_preference(self):
        self.create_user('lorenz', 'hunter', 'student')
        self.login_user('lorenz', 'hunter')

        rv = self.app.post('/profile/add_preferences', data=dict(
            preference='academic'
        ), follow_redirects=True)

        assert rv.status_code == 200
        rv = self.app.post('/profile/subtract_preferences', data=dict(
            preference='academic'
        ), follow_redirects=True)

        assert rv.status_code == 200

        with campus_hub.app.app_context():
            db = campus_hub.get_db()
            row = db.execute(
                'SELECT * FROM preferences WHERE username = ? AND preference = ?',
                ['lorenz', 'academic']
            ).fetchone()
            assert row is None

    def test_event_owner_can_edit_and_delete_event(self):
        self.create_user('lorenz', 'hunter', 'rso')
        self.login_user('lorenz', 'hunter')

        self.app.post('/add_event', data=dict(
            title='Original Event',
            description='Original description',
            location='Old Room',
            event_date='2099-04-06',
            event_time='12:00',
            category='General',
            organizer='Test Organizer'
        ), follow_redirects=True)

        rv = self.app.post('/edit_event/1', data=dict(
            title='Updated Event',
            description='Updated description',
            location='New Room',
            event_date='2099-04-07',
            event_time='13:00',
            category='Academic',
            organizer='Updated Organizer'
        ), follow_redirects=True)

        assert b'Event updated successfully.' in rv.data
        assert b'Updated Event' in rv.data
        assert b'Edit' in rv.data

        rv = self.app.post('/delete_event/1', follow_redirects=True)
        assert b'Event deleted.' in rv.data
        assert b'Updated Event' not in rv.data

    def test_non_owner_cannot_edit_event(self):
        self.create_user('owner', 'pass123', 'rso')
        self.create_user('other', 'pass123', 'rso')
        self.login_user('owner', 'pass123')
        self.app.post('/add_event', data=dict(
            title='Owner Event',
            description='Owner description',
            location='Room',
            event_date='2099-04-06',
            event_time='12:00',
            category='General',
            organizer='Owner'
        ), follow_redirects=True)
        self.app.post('/logout', follow_redirects=True)
        self.login_user('other', 'pass123')

        rv = self.app.post('/edit_event/1', data=dict(
            title='Stolen Event',
            description='Nope',
            location='Room',
            event_date='2099-04-07',
            event_time='13:00',
            category='Academic',
            organizer='Other'
        ), follow_redirects=True)

        assert b'You can only edit events you created.' in rv.data

    def test_profile_escapes_saved_event_descriptions(self):
        self.create_user('rokin', 'pass123', 'student')
        self.login_user('rokin', 'pass123')
        self.create_event()
        self.app.post('/rsvp/1', follow_redirects=True)

        rv = self.app.get('/profile', follow_redirects=True)
        assert b'&lt;strong&gt;HTML&lt;/strong&gt; allowed here' in rv.data

    def test_new_accounts_store_password_hashes(self):
        self.app.post('/', data=dict(
            from_create='1',
            username='newuser',
            password='pass123',
            acc_option='student'
        ), follow_redirects=True)

        with campus_hub.app.app_context():
            db = campus_hub.get_db()
            row = db.execute(
                'SELECT password FROM login WHERE username = ?',
                ['newuser']
            ).fetchone()
            assert row['password'] != campus_hub.encryptor('pass123')
            assert campus_hub.password_matches(row['password'], 'pass123')

if __name__ == "__main__":
    unittest.main()
