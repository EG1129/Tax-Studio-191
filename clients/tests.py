from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse
from .models import Client, ClientNote


class ClientModelTests(TestCase):
    
    def test_saved_client_displays_its_name(self):
        client = Client.objects.create(display_name="Example Bakery")
        saved_client = Client.objects.get(pk=client.pk)
        self.assertEqual(str(saved_client), "Example Bakery")


    def test_client_notes_include_own_note_and_alert(self):
        bakery = Client.objects.create(display_name="Example Bakery")
        dental = Client.objects.create(display_name="River Dental")

        note = bakery.notes.create(message="Prefers email.")
        alert = bakery.notes.create(
            kind=ClientNote.Kind.ALERT,
            message="Confirm mailing address.",
        )
        dental.notes.create(message="Call after noon.")

        self.assertEqual(note.kind, ClientNote.Kind.NOTE)
        self.assertCountEqual(bakery.notes.all(), [note, alert])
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
    
    def test_deleting_preparer_keeps_client_record(self):
        preparer = get_user_model().objects.create_user(username="test_preparer")
        client = Client.objects.create(
            display_name="Example Bakery",
            assigned_preparer=preparer,
        )

        preparer.delete()
        client.refresh_from_db()

        self.assertIsNone(client.assigned_preparer_id)