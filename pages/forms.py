from django import forms
from .models import Contact


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'address', 'phone_number']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Your full name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control', 'placeholder': 'you@example.com'
            }),
            'address': forms.Textarea(attrs={
                'class': 'form-control', 'placeholder': 'Your address', 'rows': 3
            }),
            'phone_number': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': '03XXXXXXXXX'
            }),
        }
