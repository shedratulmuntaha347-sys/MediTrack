from django import forms
from .models import Medicine

class MedicineForm(forms.ModelForm):
    class Meta:
        model=Medicine
        fields=[
            'medicine_name',
            'dosage',
            'medicine_time',
            'start_date',
            'end_date',
            'instructions',
        ]

        widgets={
            'medicine_time':forms.TimeInput(attrs={'type':'time'}),
            'start_date':forms.DateInput(attrs={'type':'date'}),
            'end_date':forms.DateInput(attrs={'type':'date'}),
        }