from django import forms
from .models import StaffProfile
from accounts.models import User

class StaffUserForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(), help_text="Default is: Firstname@123")
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password']
        
    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])
        user.is_staff_member = True
        if commit:
            user.save()
        return user

class StaffProfileForm(forms.ModelForm):
    class Meta:
        model = StaffProfile
        fields = ['employee_id', 'department', 'designation', 'contact_number']
