from django.db import models
import re
from django.core.exceptions import ValidationError


def validate_number(value):
    if not re.match(r'^[6-9]\d{9}$', value):
        raise ValidationError("This number is not suitable for indian standards...")

class ContactGroup(models.Model):
    name = models.CharField(max_length=200)
    def __str__(self):
        return f"{self.name}"
    


class Contact(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField(blank=True, null=True)
    phone_number = models.CharField(max_length=200, unique=True, validators=[validate_number])
    contact_picture = models.ImageField(upload_to='contact_pictures/', blank=True, null=True)
    contact_group = models.ForeignKey(ContactGroup, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return f"{self.name} {self.phone_number}"
    


