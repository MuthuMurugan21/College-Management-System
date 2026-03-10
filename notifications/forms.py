from django import forms
from .models import Notification

class NotificationForm(forms.ModelForm):
    class Meta:
        model = Notification
        fields = ['title', 'message', 'target_audience']
        widgets = {
            'message': forms.Textarea(attrs={'rows': 4}),
        }
