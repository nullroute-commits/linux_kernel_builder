from django.test import TestCase


class CoreAppTestCase(TestCase):
    """Basic test case to verify Django setup."""

    def test_django_setup(self):
        """Test that Django is properly configured."""
        self.assertTrue(True)

    def test_core_app_loaded(self):
        """Test that the core app is loaded in INSTALLED_APPS."""
        from django.conf import settings
        self.assertIn('core', settings.INSTALLED_APPS)
