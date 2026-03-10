from django.db import models
from students.models import StudentProfile

class FeeDetail(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='fees')
    semester_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    lab_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    hostel_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    transport_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    fine = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    other_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    due_date = models.DateField()
    status = models.CharField(max_length=20, choices=[('Paid', 'Paid'), ('Pending', 'Pending')])
    paid_on = models.DateField(null=True, blank=True)
    
    @property
    def total_amount(self):
        return self.semester_fee + self.lab_fee + self.hostel_fee + self.transport_fee + self.fine + self.other_fee

    @property
    def amount_paid(self):
        return self.total_amount if self.status == 'Paid' else 0

    @property
    def balance(self):
        return 0 if self.status == 'Paid' else self.total_amount

    def __str__(self):
        return f"{self.student.register_number} - Total: {self.total_amount} - {self.status}"
