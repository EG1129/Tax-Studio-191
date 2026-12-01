from django.db import models
from django.conf import settings

# Create your models here.

class Client(models.Model):
    display_name = models.CharField(max_length=200)

    def __str__(self):
        return self.display_name

class Client(models.Model):
    display_name = models.CharField(max_length=200)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=40, blank=True)
    street_address = models.CharField(max_length=200, blank=True)
    apartment_or_suite = models.CharField(max_length=50, blank=True)
    city = models.CharField(max_length=100, blank=True)
    state_or_region = models.CharField(max_length=100, blank=True)
    postal_code = models.CharField(max_length=20, blank=True)
    country = models.CharField(max_length=100, blank=True)

    assigned_preparer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name="assigned_clients",
    )
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.display_name


class ClientDocument(models.Model):
    class Kind(models.TextChoices):
        ID = "id", "ID"
        W2 = "w2", "W-2"
        FORM_1099 = "1099", "1099"
        OTHER = "other", "Other"

    client = models.ForeignKey(
        Client,
        on_delete=models.CASCADE,
        related_name="documents",
    )
    kind = models.CharField(max_length=10, choices=Kind.choices)
    file = models.FileField(upload_to="client_documents/%Y/%m/")
    tax_year = models.PositiveSmallIntegerField(blank=True, null=True)

    def __str__(self):
        return f"{self.client.display_name} — {self.get_kind_display()}"
    

class ClientNote(models.Model):
    class Kind(models.TextChoices):
        NOTE = "note", "Note"
        ALERT = "alert", "Alert"

    client = models.ForeignKey(
        Client,
        on_delete=models.CASCADE,
        related_name="notes",
    )
    kind = models.CharField(max_length=10, choices=Kind.choices, default=Kind.NOTE)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.get_kind_display()} — {self.client.display_name}"