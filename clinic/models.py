from django.db import models

class Appointment(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    DOCTOR_CHOICES = [
        ('dr_ahmed', 'Dr. Sarah Ahmed – General Practice'),
        ('dr_patel', 'Dr. Raj Patel – Cardiology'),
        ('dr_moore', 'Dr. Lisa Moore – Pediatrics'),
        ('dr_garcia', 'Dr. Carlos Garcia – Orthopedics'),
        ('dr_kim', 'Dr. Jennifer Kim – Dermatology'),
        ('dr_okafor', 'Dr. Emeka Okafor – Neurology'),
    ]
    patient_name = models.CharField(max_length=100)
    patient_email = models.EmailField()
    patient_phone = models.CharField(max_length=20)
    doctor = models.CharField(max_length=50, choices=DOCTOR_CHOICES)
    date = models.DateField()
    time = models.TimeField()
    reason = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient_name} → {self.get_doctor_display()} on {self.date}"

    class Meta:
        ordering = ['-date', '-time']


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} – {self.subject}"

    class Meta:
        ordering = ['-created_at']
