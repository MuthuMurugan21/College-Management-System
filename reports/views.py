import io
import openpyxl
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from students.models import StudentProfile
from fees.models import FeeDetail
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph

@login_required
def export_students_excel(request):
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser):
        return HttpResponse('Unauthorized', status=401)
        
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename=students.xlsx'
    
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Students"
    
    columns = ['Name', 'Register Number', 'DOB', 'Branch', 'Father Name', 'Contact', 'Email']
    ws.append(columns)
    
    for student in StudentProfile.objects.all():
        ws.append([
            student.user.get_full_name(),
            student.register_number,
            student.dob.strftime('%Y-%m-%d') if student.dob else '',
            student.branch,
            student.father_name,
            student.contact_number,
            student.user.email
        ])
        
    wb.save(response)
    return response

@login_required
def export_fees_collection_excel(request):
    """Export all paid fee records with full breakdown."""
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser):
        return HttpResponse('Unauthorized', status=401)

    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename=fees_collection.xlsx'

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Fee Collection"

    columns = [
        'Student Name', 'Register Number',
        'Semester Fee', 'Lab Fee', 'Hostel Fee', 'Transport Fee', 'Fine', 'Other Fee',
        'Total Amount', 'Status', 'Paid On', 'Due Date'
    ]
    ws.append(columns)

    for fee in FeeDetail.objects.filter(status='Paid').select_related('student__user'):
        ws.append([
            fee.student.user.get_full_name(),
            fee.student.register_number,
            float(fee.semester_fee),
            float(fee.lab_fee),
            float(fee.hostel_fee),
            float(fee.transport_fee),
            float(fee.fine),
            float(fee.other_fee),
            float(fee.total_amount),
            fee.status,
            fee.paid_on.strftime('%Y-%m-%d') if fee.paid_on else '',
            fee.due_date.strftime('%Y-%m-%d') if fee.due_date else '',
        ])

    wb.save(response)
    return response


@login_required
def export_fees_pending_excel(request):
    """Export all pending fee records with full breakdown."""
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser):
        return HttpResponse('Unauthorized', status=401)

    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename=pending_fees.xlsx'

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Pending Fees"

    columns = [
        'Student Name', 'Register Number',
        'Semester Fee', 'Lab Fee', 'Hostel Fee', 'Transport Fee', 'Fine', 'Other Fee',
        'Total Due', 'Due Date'
    ]
    ws.append(columns)

    for fee in FeeDetail.objects.filter(status='Pending').select_related('student__user'):
        ws.append([
            fee.student.user.get_full_name(),
            fee.student.register_number,
            float(fee.semester_fee),
            float(fee.lab_fee),
            float(fee.hostel_fee),
            float(fee.transport_fee),
            float(fee.fine),
            float(fee.other_fee),
            float(fee.total_amount),
            fee.due_date.strftime('%Y-%m-%d') if fee.due_date else '',
        ])

    wb.save(response)
    return response


@login_required
def export_fees_receipts_excel(request):
    """Export all fee receipts (paid records) as a receipt-style report."""
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser):
        return HttpResponse('Unauthorized', status=401)

    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename=fee_receipts.xlsx'

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Fee Receipts"

    columns = [
        'Receipt #', 'Student Name', 'Register Number',
        'Semester Fee', 'Lab Fee', 'Hostel Fee', 'Transport Fee', 'Fine', 'Other Fee',
        'Total Paid', 'Paid On'
    ]
    ws.append(columns)

    for idx, fee in enumerate(FeeDetail.objects.filter(status='Paid').select_related('student__user').order_by('paid_on'), start=1):
        ws.append([
            idx,
            fee.student.user.get_full_name(),
            fee.student.register_number,
            float(fee.semester_fee),
            float(fee.lab_fee),
            float(fee.hostel_fee),
            float(fee.transport_fee),
            float(fee.fine),
            float(fee.other_fee),
            float(fee.total_amount),
            fee.paid_on.strftime('%Y-%m-%d') if fee.paid_on else '',
        ])

    wb.save(response)
    return response

@login_required
def generate_id_card_pdf(request):
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser):
        return HttpResponse('Unauthorized', status=401)
        
    if request.method == 'POST':
        reg_num = request.POST.get('register_number')
        student = get_object_or_404(StudentProfile, register_number=reg_num)
        
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename=ID_{reg_num}.pdf'
        
        buffer = io.BytesIO()
        p = canvas.Canvas(buffer, pagesize=(250, 400))
        
        # Draw Card Background
        p.setFillColorRGB(0.9, 0.9, 0.95)
        p.rect(10, 10, 230, 380, fill=1)
        
        # Header
        p.setFillColorRGB(0.1, 0.2, 0.5)
        p.rect(10, 340, 230, 50, fill=1)
        p.setFillColor(colors.white)
        p.setFont("Helvetica-Bold", 14)
        p.drawCentredString(125, 360, "Engineering College")
        
        p.setFillColor(colors.black)
        p.setFont("Helvetica-Bold", 16)
        p.drawCentredString(125, 230, student.user.get_full_name())
        
        p.setFont("Helvetica", 12)
        p.drawString(30, 190, f"ID: {student.register_number}")
        p.drawString(30, 170, f"DOB: {student.dob.strftime('%d-%m-%Y') if student.dob else ''}")
        p.drawString(30, 150, f"Branch: {student.branch}")
        p.drawString(30, 130, f"Contact: {student.contact_number}")
        
        p.showPage()
        p.save()
        
        pdf = buffer.getvalue()
        buffer.close()
        response.write(pdf)
        return response
        
    return redirect('admin_dashboard')

@login_required
def generate_bonafide_pdf(request):
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser):
        return HttpResponse('Unauthorized', status=401)
        
    if request.method == 'POST':
        reg_num = request.POST.get('register_number')
        student = get_object_or_404(StudentProfile, register_number=reg_num)
        
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename=Bonafide_{reg_num}.pdf'
        
        buffer = io.BytesIO()
        p = canvas.Canvas(buffer, pagesize=letter)
        
        p.setFont("Helvetica-Bold", 24)
        p.drawCentredString(300, 700, "ENGINEERING COLLEGE")
        
        p.setFont("Helvetica-Bold", 18)
        p.drawCentredString(300, 650, "BONAFIDE CERTIFICATE")
        
        p.setFont("Helvetica", 14)
        text = f"This is to certify that Mr./Ms. {student.user.get_full_name()} " \
               f"bearing Register Number {student.register_number} is a bonafide " \
               f"student of this institution studying in {student.branch}."
               
        styles = getSampleStyleSheet()
        style = styles['Normal']
        style.fontSize = 14
        style.leading = 20
        
        para = Paragraph(text, style)
        para.wrapOn(p, 400, 200)
        para.drawOn(p, 100, 500)
        
        p.drawString(100, 400, "Date: _________________")
        p.drawString(400, 400, "Principal Signature")
        
        p.showPage()
        p.save()
        
        pdf = buffer.getvalue()
        buffer.close()
        response.write(pdf)
        return response
        
    return redirect('admin_dashboard')
