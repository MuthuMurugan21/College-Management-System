from django import forms
from .models import Course

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['name', 'code', 'program_type', 'duration_years', 'branches', 'level', 'description']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }
