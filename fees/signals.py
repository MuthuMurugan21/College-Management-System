from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import EmailMessage
from django.conf import settings
from .models import FeeDetail
from reportlab.pdfgen import canvas
import io

@receiver(post_save, sender=FeeDetail)
def send_fee_receipt(sender, instance, created, **kwargs):
    if not created and instance.status == 'Paid':
        # Generate simple PDF receipt
        buffer = io.BytesIO()
        p = canvas.Canvas(buffer)
        p.drawString(100, 750, "FEE RECEIPT - ENGINEERING COLLEGE")
        p.drawString(100, 700, f"Receipt No: {instance.id}")
        p.drawString(100, 680, f"Student: {instance.student.user.get_full_name()} ({instance.student.register_number})")
        y = 660
        if instance.semester_fee > 0:
            p.drawString(100, y, f"Semester Fee: INR {instance.semester_fee}")
            y -= 20
        if instance.lab_fee > 0:
            p.drawString(100, y, f"Lab Fee: INR {instance.lab_fee}")
            y -= 20
        if instance.hostel_fee > 0:
            p.drawString(100, y, f"Hostel Fee: INR {instance.hostel_fee}")
            y -= 20
        if instance.transport_fee > 0:
            p.drawString(100, y, f"Transport Fee: INR {instance.transport_fee}")
            y -= 20
        if instance.fine > 0:
            p.drawString(100, y, f"Fine: INR {instance.fine}")
            y -= 20
        if instance.other_fee > 0:
            p.drawString(100, y, f"Other Fees: INR {instance.other_fee}")
            y -= 20
            
        y -= 10
        p.drawString(100, y, f"Total Amount Paid: INR {instance.total_amount}")
        y -= 20
        p.drawString(100, y, f"Status: {instance.status}")
        p.showPage()
        p.save()
        pdf = buffer.getvalue()
        buffer.close()

        # Send Email
        try:
            email = EmailMessage(
                subject='Fee Payment Receipt - Engineering College',
                body='Dear Student,\n\nPlease find attached the receipt for your recent fee payment.\n\nRegards,\nAdmin',
                from_email='admin@engineeringcollege.edu',
                to=[instance.student.user.email],
            )
            email.attach(f'Receipt_{instance.id}.pdf', pdf, 'application/pdf')
            # Assuming EMAIL_BACKEND is configured. We use console backend in dev.
            email.send(fail_silently=True)
        except Exception as e:
            pass
