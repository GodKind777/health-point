from django import forms
from .models import Appointment, ContactMessage
import datetime

class AppointmentForm(forms.ModelForm):
    date = forms.DateField(
        widget=forms.DateInput(attrs={
            'type': 'date',
            'min': datetime.date.today().isoformat(),
            'class': 'form-control'
        })
    )
    time = forms.TimeField(
        widget=forms.Select(attrs={'class': 'form-control'}, choices=[
            ('08:00', '8:00 AM'), ('08:30', '8:30 AM'),
            ('09:00', '9:00 AM'), ('09:30', '9:30 AM'),
            ('10:00', '10:00 AM'), ('10:30', '10:30 AM'),
            ('11:00', '11:00 AM'), ('11:30', '11:30 AM'),
            ('13:00', '1:00 PM'), ('13:30', '1:30 PM'),
            ('14:00', '2:00 PM'), ('14:30', '2:30 PM'),
            ('15:00', '3:00 PM'), ('15:30', '3:30 PM'),
            ('16:00', '4:00 PM'), ('16:30', '4:30 PM'),
        ])
    )
    class Meta:
        model = Appointment
        fields = ['patient_name', 'patient_email', 'patient_phone', 'doctor', 'date', 'time', 'reason']
        widgets = {
            'patient_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your full name'}),
            'patient_email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'your@email.com'}),
            'patient_phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+1 (555) 000-0000'}),
            'doctor': forms.Select(attrs={'class': 'form-control'}),
            'reason': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Briefly describe your symptoms or reason for visit...'}),
        }

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your full name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'your@email.com'}),
            'subject': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'How can we help?'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Write your message here...'}),
        }
