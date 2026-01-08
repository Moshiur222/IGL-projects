from django.db import models

class Candidate(models.Model):
    STATUS_CHOICES = [
        ('applied', 'Applied'),
        ('passed', 'Passed'),
        ('rejected', 'Rejected'),
        ('hired', 'Hired'),
    ]

    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)
    experience_years = models.IntegerField()
    previous_experience = models.JSONField()
    age = models.IntegerField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='applied'
    )

    def __str__(self):
        return self.name
