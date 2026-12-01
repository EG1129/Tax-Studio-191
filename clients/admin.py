from django.contrib import admin
from .models import Client, ClientDocument, ClientNote

from .models import Client, ClientDocument


class ClientDocumentInline(admin.TabularInline):
    model = ClientDocument
    extra = 0

class ClientNoteInline(admin.StackedInline):
    model = ClientNote
    verbose_name_plural = "Notes and alerts"
    fields = ["kind", "message", "created_at"]
    readonly_fields = ["created_at"]
    extra = 0

@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    search_fields = ["display_name"]
    list_display = ["display_name", "assigned_preparer", "is_active"]
    list_filter = ["is_active", "assigned_preparer"]
    inlines = [ClientDocumentInline, ClientNoteInline]
