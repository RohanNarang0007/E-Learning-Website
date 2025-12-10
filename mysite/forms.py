from django import forms
from .models import Image
from .models import Contact
from django.core.validators import EmailValidator

class ImageForm(forms.ModelForm):
    class Meta:
        model = Image
        fields = ("photo","desc")

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ("name", "email", "subject", "message")

    name = forms.CharField(widget=forms.TextInput(attrs={"placeholder": "Your Name"}))
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={"placeholder": "Your Email"}), validators=[EmailValidator()])
    message = forms.CharField(
        widget=forms.Textarea(attrs={"placeholder": "Your Message"})
    )
    subject = forms.CharField(widget=forms.TextInput(attrs={"placeholder": "Subject"}))