from django.test import TestCase

from .models import Client


class ClientModelTests(TestCase):
    def test_saved_client_displays_its_name(self):
        client = Client.objects.create(display_name="Example Bakery")
        saved_client = Client.objects.get(pk=client.pk)
        self.assertEqual(str(saved_client), "Example Bakery")
# Create your tests here.
