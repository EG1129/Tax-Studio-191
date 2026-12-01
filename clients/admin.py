from django.contrib import admin

from .models import Client, ClientDocument


class ClientDocumentInline(admin.TabularInline):
    model = ClientDocument
    extra = 0


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    search_fields = ["display_name"]
    inlines = [ClientDocumentInline]
