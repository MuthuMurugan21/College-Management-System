from django import forms
from .models import StudentProfile
from accounts.models import User

class StudentUserForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(), help_text="Default is: last 4 digits of reg + DOB(DDMMYY)")
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password']
        
    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])
        user.is_student = True
        if commit:
            user.save()
        return user

class StudentProfileForm(forms.ModelForm):
    class Meta:
        model = StudentProfile
        fields = ['register_number', 'dob', 'branch', 'year', 'student_type', 'is_transport_student', 'father_name', 'contact_number', 'address']
        widgets = {
            'dob': forms.DateInput(attrs={'type': 'date'}),
            'address': forms.Textarea(attrs={'rows': 3}),
        }
