from django.db import models
from django.contrib.auth.models import User

class Medicine(models.Model):
    user=models.ForeignKey(User, on_delete=models.CASCADE)
    medicine_name=models.CharField(max_length=100)
    dosage=models.CharField(max_length=100)
    medicine_time=models.TimeField()
    start_date=models.DateField()
    end_date=models.DateField()
    instructions=models.TextField(blank=True, null=True)

    def __str__(self):
        return self.medicine_name
