from django.db import models

status_choices = [
    ('Pending', 'Pending'),
    ('Approved', 'Approved'),
    ('Rejected', 'Rejected'),
]

role_choices = [
    ('User', 'User'),
    ('Admin', 'Admin'),
]

class User(models.Model):
    first_name = models.CharField(max_length=250)
    last_name = models.CharField(max_length=250)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    message = models.TextField()
    status = models.CharField(max_length=50, default='Pending', choices=status_choices)
    role = models.CharField(max_length=50, default='User', choices=role_choices)
    
    def __str__(self):
        return self.first_name
