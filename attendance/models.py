from django.db import models
from students.models import StudentProfile
from staff.models import StaffProfile

class AttendanceRecord(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='attendance_records')
    date = models.DateField()
    status = models.CharField(max_length=10, choices=[('Present', 'Present'), ('Absent', 'Absent'), ('Leave', 'Leave')])
    marked_by = models.ForeignKey(StaffProfile, on_delete=models.SET_NULL, null=True)
    
    class Meta:
        unique_together = ('student', 'date')
        
    def __str__(self):
        return f"{self.student.register_number} - {self.date} - {self.status}"

class LeaveRequest(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='leave_requests')
    from_date = models.DateField()
    to_date = models.DateField()
    reason = models.TextField()
    status = models.CharField(max_length=20, choices=[('Pending', 'Pending'), ('Accepted', 'Accepted'), ('Rejected', 'Rejected')], default='Pending')
    reviewed_by = models.ForeignKey(StaffProfile, on_delete=models.SET_NULL, null=True, blank=True)
    
    def __str__(self):
        return f"LeaveRequest {self.student.register_number} - {self.status}"
