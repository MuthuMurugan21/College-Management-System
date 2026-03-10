from django.db import models

class Course(models.Model):
    name = models.CharField(max_length=200)
    code = models.CharField(max_length=20, default="", blank=True)
    program_type = models.CharField(max_length=50, choices=[('B.E', 'B.E'), ('B.Tech', 'B.Tech'), ('M.E', 'M.E'), ('MBA', 'MBA'), ('Diploma', 'Diploma')], default='B.E')
    duration_years = models.IntegerField(default=4)
    branches = models.CharField(max_length=200, null=True, blank=True, help_text="Comma separated branches")
    level = models.CharField(max_length=50, choices=[('UG', 'UG'), ('PG', 'PG')], default='UG')
    description = models.TextField(null=True, blank=True)
    
    def __str__(self):
        return self.name

class GalleryImage(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='gallery/')
    category = models.CharField(max_length=50, choices=[('Campus', 'Campus'), ('Lab', 'Lab'), ('Event', 'Event')])
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title
