from django.db import models
from django.conf import settings

class Notification(models.Model):
    TARGET_CHOICES = [
        ('All', 'All'),
        ('Student', 'Student'),
        ('Staff', 'Staff'),
    ]
    title = models.CharField(max_length=200)
    message = models.TextField()
    target_audience = models.CharField(max_length=50, choices=TARGET_CHOICES, default='All')
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    
    def __str__(self):
        return self.title
