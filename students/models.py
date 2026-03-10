from django.db import models
from django.conf import settings

class StudentProfile(models.Model):
    STUDENT_TYPE_CHOICES = [
        ('Regular', 'Regular'),
        ('Irregular', 'Irregular'),
        ('Hostel', 'Hostel'),
    ]
    YEAR_CHOICES = [
        ('1', 'First Year'),
        ('2', 'Second Year'),
        ('3', 'Third Year'),
        ('4', 'Final Year'),
    ]
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='student_profile')
    register_number = models.CharField(max_length=20, unique=True)
    dob = models.DateField()
    branch = models.CharField(max_length=100)
    year = models.CharField(max_length=1, choices=YEAR_CHOICES, default='1')
    student_type = models.CharField(max_length=20, choices=STUDENT_TYPE_CHOICES, default='Regular')
    is_transport_student = models.BooleanField(default=False, help_text="Check if student avails college transport")
    profile_photo = models.ImageField(upload_to='students/profiles/', null=True, blank=True)
    father_name = models.CharField(max_length=100, null=True, blank=True)
    contact_number = models.CharField(max_length=15, null=True, blank=True)
    address = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"{self.user.get_full_name()} ({self.register_number})"

class SubjectMark(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='marks')
    subject_name = models.CharField(max_length=100)
    marks_obtained = models.DecimalField(max_digits=5, decimal_places=2)
    max_marks = models.DecimalField(max_digits=5, decimal_places=2, default=100)
    exam_name = models.CharField(max_length=100)
    
    def __str__(self):
        return f"{self.student.register_number} - {self.subject_name}"
