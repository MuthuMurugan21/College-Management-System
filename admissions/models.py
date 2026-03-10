from django.db import models

class AdmissionApplication(models.Model):
    ADMISSION_FOR_CHOICES = [
        ('BE First Year', 'BE First Year'),
        ('BE Lateral Entry', 'BE Lateral Entry'),
        ('BE Transfer', 'BE Transfer'),
        ('ME', 'ME'),
    ]

    name = models.CharField(max_length=200)
    father_name = models.CharField(max_length=200)
    register_number = models.CharField(max_length=50, verbose_name="+2 Register Number / UG Hall Ticket Number")
    dob = models.DateField(verbose_name="Date of Birth")
    gender = models.CharField(max_length=20)
    religion = models.CharField(max_length=50)
    community = models.CharField(max_length=50)
    
    residence_address = models.TextField()
    same_as_permanent = models.BooleanField(default=False)
    permanent_address = models.TextField()
    district = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)
    
    mobile_number = models.CharField(max_length=15)
    parent_mobile = models.CharField(max_length=15)
    email = models.EmailField()
    
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]

    admission_for = models.CharField(max_length=50, choices=ADMISSION_FOR_CHOICES)
    branch_preferred = models.CharField(max_length=100)
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    declaration_accepted = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.admission_for} - {self.status}"
