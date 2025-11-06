from django.contrib import admin
from .models import ContactGroup, Contact

# Register your models here.

@admin.register(ContactGroup)
class ContactGroupAdmin(admin.ModelAdmin):
    list_display = ('id', 'name',)
    search_fields = ('name',)

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone_number', 'contact_group',)
    search_fields = ('name', 'email', 'phone_number',)
    list_filter = ('contact_group',)