import unittest
from personal_app import app

class TestDashboardBug(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()
        self.client.testing = True

    def test_dashboard_redirect_behavior(self):
        """
        Test that accessing /dashboard redirects to /en/dashboard or renders the dashboard.

        Currently (buggy behavior):
        /dashboard -> 308 Redirect to /dashboard/ -> 302 Redirect to /en/ (Home)

        Expected behavior:
        /dashboard -> 200 OK (renders English dashboard) OR 302 Redirect to /en/dashboard
        """
        response = self.client.get('/dashboard', follow_redirects=True)

        # We expect the final page to be the dashboard, not the home page.
        # We can check the content or the request path.

        # If the bug is present, it redirects to home page, so we might see "Fehmi Katar" or home page specific text.
        # If fixed, we should see "Verkaufsanalyse-Dashboard" (from the dashboard template).

        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Verkaufsanalyse-Dashboard', response.data, "Should be on the dashboard page")
