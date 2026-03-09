from django.db import models

class Official(models.Model):
    POSITION_CHOICES = [
        ('Barangay Captain', 'Barangay Captain'),
        ('Barangay Kagawad', 'Barangay Kagawad'),
        ('SK Chairman',      'SK Chairman'),
        ('SK Kagawad',       'SK Kagawad'),
    ]

    official_id    = models.AutoField(primary_key=True)
    firstname      = models.CharField(max_length=100)
    lastname       = models.CharField(max_length=100)
    position       = models.CharField(max_length=50, choices=POSITION_CHOICES)
    username       = models.CharField(max_length=100, unique=True)
    password       = models.CharField(max_length=255)
    contact_number = models.CharField(max_length=20, blank=True)
    email          = models.EmailField(blank=True)
    created_at     = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.firstname} {self.lastname} — {self.position}"
