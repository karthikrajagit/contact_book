from django import forms
from .models import Contact, ContactGroup


class ContactForm(forms.ModelForm):

    contact_group = forms.ModelChoiceField(
        queryset=ContactGroup.objects.all(),
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )

    
    class Meta:
        model = Contact
        fields = ['name', 'phone_number', 'email', 'contact_picture', 'contact_group']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
        }                          

        labels = {
            'name': 'Name',
            'phone_number': 'Phone Number',
            'email': 'Email',
            'contact_picture': 'Contact Picture',
            'contact_group': 'Contact Group',
        }