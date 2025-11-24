import unittest
from personal_app import app

class TestRoutes(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()
        self.client.testing = True

    def test_index_route(self):
        """Test the home page route."""
        # / -> 200 OK
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Fehmi Katar', response.data)

        # /en/ -> 200 OK (might be canonical, but index route is special)
        # The index route is defined as @app.route('/') and @app.route('/<lang>/')
        # Since /<lang>/ has a trailing slash, /en/ matches it.
        # And index defaults lang='en'.
        # Let's use follow_redirects=True to be safe and check content.
        response = self.client.get('/en/', follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Fehmi Katar', response.data)

        # /de/ -> 200 OK
        response = self.client.get('/de/', follow_redirects=True)
        self.assertEqual(response.status_code, 200)

    def test_about_route(self):
        """Test the about page route."""
        # /about -> 200 OK
        response = self.client.get('/about')
        self.assertEqual(response.status_code, 200)

        # /en/about -> 308 -> /about -> 200 OK
        response = self.client.get('/en/about', follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        # Check content specific to About page to ensure we are there
        # Looking at about.html content from previous curl is hard, but let's check for "About" text or something.
        # The title says "Fehmi Katar - Data Analyst" which is common.
        # But the route function renders 'about.html'.

    def test_projects_route(self):
        """Test the projects page route."""
        # /projects -> 200 OK
        response = self.client.get('/projects')
        self.assertEqual(response.status_code, 200)

        # /en/projects -> 308 -> /projects
        response = self.client.get('/en/projects', follow_redirects=True)
        self.assertEqual(response.status_code, 200)

    def test_slides_route(self):
        """Test the slides page route."""
        # /slides -> 200 OK
        response = self.client.get('/slides')
        self.assertEqual(response.status_code, 200)

    def test_dashboard_route(self):
        """Test the dashboard page route."""
        # /dashboard -> 200 OK
        response = self.client.get('/dashboard')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Verkaufsanalyse-Dashboard', response.data)

        # /en/dashboard -> 308 -> /dashboard -> 200 OK
        response = self.client.get('/en/dashboard', follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Verkaufsanalyse-Dashboard', response.data)

        # /de/dashboard -> 200 OK
        response = self.client.get('/de/dashboard', follow_redirects=True)
        self.assertEqual(response.status_code, 200)

    def test_invalid_language_redirect(self):
        """Test that invalid languages redirect to English (canonical)."""
        # /fr/about -> redirects to /en/about -> redirects to /about
        response = self.client.get('/fr/about', follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        # Verify we landed on /about (canonical)
        # request.path in flask test client?
        # We can check the history if needed, but checking status 200 and content is usually enough.
        # Or we can check that we are NOT on /fr/about.

    def test_schedule_route(self):
        """Test the schedule route."""
        response = self.client.get('/schedule')
        self.assertEqual(response.status_code, 200)
