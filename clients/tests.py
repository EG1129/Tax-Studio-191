from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse

from .models import Client


class ClientModelTests(TestCase):
    def test_saved_client_displays_its_name(self):
        client = Client.objects.create(display_name="Example Bakery")
        saved_client = Client.objects.get(pk=client.pk)
        self.assertEqual(str(saved_client), "Example Bakery")
# Create your tests here.

class ClientAdminSearchTests(TestCase):
    def test_search_filters_clients_by_partial_name(self):
        admin_user = get_user_model().objects.create_superuser(username="tester")
        self.client.force_login(admin_user)

        Client.objects.create(display_name="Example Bakery")
        Client.objects.create(display_name="River Dental")

        url = reverse("admin:clients_client_changelist")
        response = self.client.get(url, {"q": "bake"})

        self.assertContains(response, "Example Bakery")
        self.assertNotContains(response, "River Dental")
