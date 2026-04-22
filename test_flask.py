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

    def add_preference(self, preference: str):
        return self.app.get('/profile/add_preferences', data=dict(
            preference=preference
        ), follow_redirects=True)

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
        assert b'RSVPS' in rv.data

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

        rv = self.app.get('/profile/add_preferences', query_string=dict(
            preference='lecture'
        ), follow_redirects=True)

        assert rv.status_code == 200

        with campus_hub.app.app_context():
            db = campus_hub.get_db()
            row = db.execute(
                'SELECT * FROM preferences WHERE username = ? AND preference = ?',
                ['rokin', 'lecture']
            ).fetchone()
            assert row is not None

    def test_subtract_preference(self):
        self.create_user('lorenz', 'hunter', 'student')
        self.login_user('lorenz', 'hunter')

        rv = self.app.get('/profile/add_preferences', query_string=dict(
            preference='lecture'
        ), follow_redirects=True)

        assert rv.status_code == 200

        with campus_hub.app.app_context():
            db = campus_hub.get_db()
            row = db.execute(
                'DELETE FROM preferences WHERE username = ? AND preference = ?',
                ['lorenz', 'lecture']
            ).fetchone()
            assert row is None

    def test_filter_by_preference(self):
        self.create_user('lorenz', 'hunter', 'rso')
        self.login_user('lorenz', 'hunter')

        rv = self.app.get('/profile/add_preferences', query_string=dict(
            preference='lecture',
            preference1='social'
        ), follow_redirects=True)

        assert rv.status_code == 200

        with campus_hub.app.app_context():
            # an exact copy from the app.py
            db = campus_hub.get_db()
            cur = db.execute('SELECT preference FROM preferences WHERE username = (?)',
                             ['lorenz'])
            preferences = cur.fetchall()
            preferences = [row['preference'] for row in preferences]
            for preference in preferences:
                # get data for a single preference.
                cur = db.execute(
                    'SELECT id, title, description, location, event_date, event_time, category, organizer '
                    'FROM events WHERE lower(category) = lower(?) ORDER BY event_date ASC;',
                    [preference]
                )
                s = cur.fetchall()
                # add this to another db.
                for row in s:
                    db.execute(
                        'INSERT INTO temp (id, title, description, location, event_date, event_time,'
                        'category, organizer) VALUES (?, ?, ?, ?, ?, ?, ?, ?)',
                        [row[0], row[1], row[2], row[3], row[4], row[5], row[6], row[7]]
                    )
                    db.commit()
            cur = db.execute('SELECT * FROM temp WHERE category = (?) AND category = (?)',
                             ['lecture', 'social'])
            rows = cur.fetchall()
            rv = self.app.post('/main', data=dict(
                events=rows,
                user_rsvps=[],
                selected_category='preference'
            ))
            assert rv.status_code == 200


if __name__ == "__main__":
    unittest.main()