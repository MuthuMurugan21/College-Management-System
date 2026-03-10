from django import forms
from .models import FeeDetail

class FeeDetailForm(forms.ModelForm):
    class Meta:
        model = FeeDetail
        fields = ['student', 'semester_fee', 'lab_fee', 'hostel_fee', 'transport_fee', 'fine', 'other_fee', 'due_date', 'status', 'paid_on']
        widgets = {
            'due_date': forms.DateInput(attrs={'type': 'date'}),
            'paid_on': forms.DateInput(attrs={'type': 'date'}),
        }
