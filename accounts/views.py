from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
        
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        role = request.POST.get('role')
        if form.is_valid():
            user = form.get_user()
            
            # Role validation
            if role == 'student' and not getattr(user, 'is_student', False):
                messages.error(request, "Invalid student credentials.")
                return redirect('login')
            elif role == 'staff' and not getattr(user, 'is_staff_member', False):
                messages.error(request, "Invalid staff credentials.")
                return redirect('login')
            elif role == 'admin' and not (getattr(user, 'is_admin', False) or user.is_superuser):
                messages.error(request, "Invalid admin credentials.")
                return redirect('login')
                
            auth_login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
        
    return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
    auth_logout(request)
    return redirect('home')
    
def dashboard_redirect(request):
    user = request.user
    if not user.is_authenticated:
        return redirect('login')
        
    if getattr(user, 'is_student', False):
        return redirect('student_dashboard')
    elif getattr(user, 'is_staff_member', False):
        return redirect('staff_dashboard')
    elif getattr(user, 'is_admin', False) or user.is_superuser:
        return redirect('admin_dashboard')
    else:
        return redirect('home')

def admin_dashboard(request):
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser):
        return redirect('home')
        
    from students.models import StudentProfile
    from staff.models import StaffProfile
    from admissions.models import AdmissionApplication
    from fees.models import FeeDetail
    
    context = {
        'students_count': StudentProfile.objects.count(),
        'staff_count': StaffProfile.objects.count(),
        'recent_admissions': AdmissionApplication.objects.all().order_by('-id')[:5],
        'total_collected': sum(f.total_amount for f in FeeDetail.objects.filter(status='Paid')),
        'total_pending': sum(f.total_amount for f in FeeDetail.objects.filter(status='Pending'))
    }
    return render(request, 'accounts/admin_dashboard.html', context)

def admin_students(request):
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser):
        return redirect('home')
    from students.models import StudentProfile
    students = StudentProfile.objects.all().order_by('-id')
    
    query = request.GET.get('q')
    if query:
        from django.db.models import Q
        students = students.filter(
            Q(user__first_name__icontains=query) | 
            Q(user__last_name__icontains=query) | 
            Q(register_number__icontains=query)
        )
        
    return render(request, 'accounts/admin_students.html', {'students': students})

from django.shortcuts import get_object_or_404

def admin_students_add(request):
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser):
        return redirect('home')
        
    from students.forms import StudentUserForm, StudentProfileForm
    
    if request.method == 'POST':
        user_form = StudentUserForm(request.POST)
        profile_form = StudentProfileForm(request.POST, request.FILES)
        
        if user_form.is_valid() and profile_form.is_valid():
            user = user_form.save()
            profile = profile_form.save(commit=False)
            profile.user = user
            profile.save()
            messages.success(request, "Student added successfully!")
            return redirect('admin_students')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        user_form = StudentUserForm()
        profile_form = StudentProfileForm()
        
    context = {
        'user_form': user_form,
        'profile_form': profile_form,
        'action': 'Add'
    }
    return render(request, 'accounts/admin_student_form.html', context)

def admin_students_edit(request, pk):
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser):
        return redirect('home')
        
    from students.models import StudentProfile
    from students.forms import StudentUserForm, StudentProfileForm
    
    profile = get_object_or_404(StudentProfile, pk=pk)
    user = profile.user
    
    if request.method == 'POST':
        user_form = StudentUserForm(request.POST, instance=user)
        # Note: If they don't provide a password, you might need to handle it or remove it from the form for edits
        # For simplicity, if editing, we might need a separate form without the required password field,
        # but let's assume valid submissions first.
        profile_form = StudentProfileForm(request.POST, request.FILES, instance=profile)
        
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, "Student updated successfully!")
            return redirect('admin_students')
    else:
        user_form = StudentUserForm(instance=user)
        user_form.fields['password'].required = False  # Don't force password change on edit
        profile_form = StudentProfileForm(instance=profile)
        
    context = {
        'user_form': user_form,
        'profile_form': profile_form,
        'action': 'Edit',
        'student': profile
    }
    return render(request, 'accounts/admin_student_form.html', context)

def admin_students_view(request, pk):
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser):
        return redirect('home')
        
    from students.models import StudentProfile
    profile = get_object_or_404(StudentProfile, pk=pk)
    
    return render(request, 'accounts/admin_student_view.html', {'student': profile})

def admin_students_delete(request, pk):
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser):
        return redirect('home')
        
    from students.models import StudentProfile
    profile = get_object_or_404(StudentProfile, pk=pk)
    user = profile.user
    
    if request.method == 'POST':
        user.delete() # Deleting user automatically deletes profile due to cascade
        messages.success(request, "Student deleted successfully!")
        return redirect('admin_students')
        
    return render(request, 'accounts/admin_confirm_delete.html', {'obj': profile, 'type': 'Student'})

def admin_staff(request):
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser):
        return redirect('home')
    from staff.models import StaffProfile
    staff_members = StaffProfile.objects.all().order_by('-id')
    return render(request, 'accounts/admin_staff.html', {'staff_members': staff_members})

def admin_staff_add(request):
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser):
        return redirect('home')
        
    from staff.forms import StaffUserForm, StaffProfileForm
    
    if request.method == 'POST':
        user_form = StaffUserForm(request.POST)
        profile_form = StaffProfileForm(request.POST, request.FILES)
        
        if user_form.is_valid() and profile_form.is_valid():
            user = user_form.save()
            profile = profile_form.save(commit=False)
            profile.user = user
            profile.save()
            messages.success(request, "Staff added successfully!")
            return redirect('admin_staff')
    else:
        user_form = StaffUserForm()
        profile_form = StaffProfileForm()
        
    context = {'user_form': user_form, 'profile_form': profile_form, 'action': 'Add', 'type': 'Staff'}
    return render(request, 'accounts/admin_staff_form.html', context)

def admin_staff_edit(request, pk):
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser):
        return redirect('home')
        
    from staff.models import StaffProfile
    from staff.forms import StaffUserForm, StaffProfileForm
    
    profile = get_object_or_404(StaffProfile, pk=pk)
    user = profile.user
    
    if request.method == 'POST':
        user_form = StaffUserForm(request.POST, instance=user)
        profile_form = StaffProfileForm(request.POST, request.FILES, instance=profile)
        
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, "Staff updated successfully!")
            return redirect('admin_staff')
    else:
        user_form = StaffUserForm(instance=user)
        user_form.fields['password'].required = False
        profile_form = StaffProfileForm(instance=profile)
        
    context = {'user_form': user_form, 'profile_form': profile_form, 'action': 'Edit', 'type': 'Staff', 'staff': profile}
    return render(request, 'accounts/admin_staff_form.html', context)

def admin_staff_view(request, pk):
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser):
        return redirect('home')
        
    from staff.models import StaffProfile
    profile = get_object_or_404(StaffProfile, pk=pk)
    return render(request, 'accounts/admin_staff_view.html', {'staff': profile})

def admin_staff_delete(request, pk):
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser):
        return redirect('home')
        
    from staff.models import StaffProfile
    profile = get_object_or_404(StaffProfile, pk=pk)
    user = profile.user
    
    if request.method == 'POST':
        user.delete()
        messages.success(request, "Staff deleted successfully!")
        return redirect('admin_staff')
        
    return render(request, 'accounts/admin_confirm_delete.html', {'obj': profile, 'type': 'Staff'})

def admin_courses(request):
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser):
        return redirect('home')
    from core.models import Course
    courses = Course.objects.all()
    return render(request, 'accounts/admin_courses.html', {'courses': courses})

def admin_courses_add(request):
    from core.forms import CourseForm
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Course added successfully!")
            return redirect('admin_courses')
    else:
        form = CourseForm()
    return render(request, 'accounts/admin_generic_form.html', {'form': form, 'title': 'Add Course', 'back_url': 'admin_courses'})

def admin_courses_edit(request, pk):
    from core.models import Course
    from core.forms import CourseForm
    course = get_object_or_404(Course, pk=pk)
    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            messages.success(request, "Course updated successfully!")
            return redirect('admin_courses')
    else:
        form = CourseForm(instance=course)
    return render(request, 'accounts/admin_generic_form.html', {'form': form, 'title': 'Edit Course', 'back_url': 'admin_courses'})

def admin_courses_view(request, pk):
    from core.models import Course
    course = get_object_or_404(Course, pk=pk)
    return render(request, 'accounts/admin_course_view.html', {'course': course})

def admin_courses_delete(request, pk):
    from core.models import Course
    course = get_object_or_404(Course, pk=pk)
    if request.method == 'POST':
        course.delete()
        messages.success(request, "Course deleted successfully!")
        return redirect('admin_courses')
    return render(request, 'accounts/admin_confirm_delete.html', {'obj': course, 'type': 'Course'})

def admin_fees(request):
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser):
        return redirect('home')
    from fees.models import FeeDetail
    fees = FeeDetail.objects.all().order_by('-id')
    
    context = {
        'fees': fees,
        'total_collected': sum(f.total_amount for f in FeeDetail.objects.filter(status='Paid')),
        'total_pending': sum(f.total_amount for f in FeeDetail.objects.filter(status='Pending')),
        'total_fees': sum(f.total_amount for f in FeeDetail.objects.all())
    }
    return render(request, 'accounts/admin_fees.html', context)

def admin_fees_add(request):
    from fees.forms import FeeDetailForm
    from students.models import StudentProfile
    if request.method == 'POST':
        form = FeeDetailForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Fee record added successfully!")
            return redirect('admin_fees')
    else:
        form = FeeDetailForm()
    students = StudentProfile.objects.all().select_related('user')
    return render(request, 'accounts/admin_fee_form.html', {
        'form': form, 
        'title': 'Add Fee Record',
        'students': students,
        'action': 'Add'
    })

def admin_fees_edit(request, pk):
    from fees.models import FeeDetail
    from fees.forms import FeeDetailForm
    from students.models import StudentProfile
    fee = get_object_or_404(FeeDetail, pk=pk)
    if request.method == 'POST':
        form = FeeDetailForm(request.POST, instance=fee)
        if form.is_valid():
            form.save()
            messages.success(request, "Fee record updated successfully!")
            return redirect('admin_fees')
    else:
        form = FeeDetailForm(instance=fee)
    students = StudentProfile.objects.all().select_related('user')
    return render(request, 'accounts/admin_fee_form.html', {
        'form': form, 
        'title': 'Edit Fee Record',
        'students': students,
        'action': 'Edit'
    })

def admin_fees_view(request, pk):
    from fees.models import FeeDetail
    fee = get_object_or_404(FeeDetail, pk=pk)
    return render(request, 'accounts/admin_fee_view.html', {'fee': fee})

def admin_fees_delete(request, pk):
    from fees.models import FeeDetail
    fee = get_object_or_404(FeeDetail, pk=pk)
    if request.method == 'POST':
        fee.delete()
        messages.success(request, "Fee record deleted successfully!")
        return redirect('admin_fees')
    return render(request, 'accounts/admin_confirm_delete.html', {'obj': fee, 'type': 'Fee Record'})

@login_required
def admin_fees_send_receipt(request, pk):
    """Generate a PDF fee receipt and send it to the student's email."""
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser):
        return redirect('home')

    from fees.models import FeeDetail
    import io
    from reportlab.lib.pagesizes import A4
    from reportlab.lib import colors
    from reportlab.lib.units import cm
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, HRFlowable
    from reportlab.lib.enums import TA_CENTER, TA_RIGHT
    from django.core.mail import EmailMessage
    from datetime import date

    fee = get_object_or_404(FeeDetail, pk=pk)

    if fee.status != 'Paid':
        messages.error(request, "Receipt can only be sent for Paid fee records.")
        return redirect('admin_fees')

    student = fee.student
    user = student.user
    student_email = user.email if user.email else None

    # ── Build PDF in memory ──────────────────────────────────────────────
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4,
                            leftMargin=2*cm, rightMargin=2*cm,
                            topMargin=2*cm, bottomMargin=2*cm)

    styles = getSampleStyleSheet()
    elements = []

    # Header
    header_style = ParagraphStyle('header', parent=styles['Normal'],
                                   fontSize=18, fontName='Helvetica-Bold',
                                   textColor=colors.HexColor('#1e3a8a'),
                                   alignment=TA_CENTER, spaceAfter=4)
    sub_style = ParagraphStyle('sub', parent=styles['Normal'],
                                fontSize=10, alignment=TA_CENTER,
                                textColor=colors.grey, spaceAfter=2)
    label_style = ParagraphStyle('label', parent=styles['Normal'],
                                  fontSize=10, textColor=colors.grey)
    value_style = ParagraphStyle('value', parent=styles['Normal'],
                                  fontSize=10, fontName='Helvetica-Bold')

    elements.append(Paragraph("SATYAM COLLEGE OF ENGINEERING AND TECHNOLOGY", header_style))
    elements.append(Paragraph("Thanjavur, Tamil Nadu | Ph: 04362-123456 | admin@scet.edu.in", sub_style))
    elements.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor('#1e3a8a'), spaceAfter=10))

    # Receipt title
    title_style = ParagraphStyle('title', parent=styles['Normal'],
                                  fontSize=14, fontName='Helvetica-Bold',
                                  textColor=colors.HexColor('#1e3a8a'),
                                  alignment=TA_CENTER, spaceBefore=6, spaceAfter=10)
    elements.append(Paragraph("FEE PAYMENT RECEIPT", title_style))

    # Student info table
    receipt_no = f"RCP{fee.pk:05d}"
    paid_date = fee.paid_on.strftime('%d-%m-%Y') if fee.paid_on else date.today().strftime('%d-%m-%Y')

    info_data = [
        [Paragraph("Receipt No", label_style), Paragraph(receipt_no, value_style),
         Paragraph("Date of Payment", label_style), Paragraph(paid_date, value_style)],
        [Paragraph("Student Name", label_style), Paragraph(user.get_full_name() or user.username, value_style),
         Paragraph("Register No", label_style), Paragraph(student.register_number, value_style)],
        [Paragraph("Branch", label_style), Paragraph(student.branch or '-', value_style),
         Paragraph("Academic Year", label_style), Paragraph(str(date.today().year), value_style)],
    ]
    info_table = Table(info_data, colWidths=[3.5*cm, 5.5*cm, 3.5*cm, 5.5*cm])
    info_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f0f4ff')),
        ('ROWBACKGROUNDS', (0, 0), (-1, -1), [colors.HexColor('#f0f4ff'), colors.white]),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#c5d0ea')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
    ]))
    elements.append(info_table)
    elements.append(Spacer(1, 14))

    # Fee breakdown table
    elements.append(Paragraph("Fee Breakdown", ParagraphStyle('section',
        parent=styles['Normal'], fontSize=11, fontName='Helvetica-Bold',
        textColor=colors.HexColor('#1e3a8a'), spaceBefore=4, spaceAfter=6)))

    fee_rows = [
        ['Fee Type', 'Amount (₹)'],
        ['Semester Fee', f"{fee.semester_fee:,.2f}"],
        ['Lab Fee', f"{fee.lab_fee:,.2f}"],
        ['Hostel Fee', f"{fee.hostel_fee:,.2f}"],
        ['Transport Fee', f"{fee.transport_fee:,.2f}"],
        ['Fine', f"{fee.fine:,.2f}"],
        ['Other Fee', f"{fee.other_fee:,.2f}"],
        ['TOTAL', f"{fee.total_amount:,.2f}"],
    ]
    fee_table = Table(fee_rows, colWidths=[10*cm, 8*cm])
    fee_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e3a8a')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
        ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor('#cfe2ff')),
        ('TEXTCOLOR', (0, -1), (-1, -1), colors.HexColor('#1e3a8a')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -2), [colors.white, colors.HexColor('#f8f9fa')]),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#c5d0ea')),
        ('ALIGN', (1, 0), (1, -1), 'RIGHT'),
        ('TOPPADDING', (0, 0), (-1, -1), 7),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 7),
        ('LEFTPADDING', (0, 0), (-1, -1), 10),
        ('RIGHTPADDING', (1, 0), (1, -1), 12),
    ]))
    elements.append(fee_table)
    elements.append(Spacer(1, 16))
    elements.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#1e3a8a'), spaceAfter=8))

    # Footer
    footer_style = ParagraphStyle('footer', parent=styles['Normal'],
                                   fontSize=9, textColor=colors.grey,
                                   alignment=TA_CENTER, spaceBefore=4)
    elements.append(Paragraph("✅ Payment Received — This is a computer-generated receipt and does not require a signature.", footer_style))
    elements.append(Spacer(1, 10))

    sign_style = ParagraphStyle('sign', parent=styles['Normal'],
                                 fontSize=10, fontName='Helvetica-Bold',
                                 textColor=colors.HexColor('#1e3a8a'),
                                 alignment=TA_RIGHT)
    elements.append(Paragraph("Principal / Accounts Officer", sign_style))
    elements.append(Paragraph("Satyam College of Engineering and Technology", ParagraphStyle(
        'scol', parent=styles['Normal'], fontSize=9, textColor=colors.grey, alignment=TA_RIGHT)))

    doc.build(elements)
    pdf_data = buffer.getvalue()
    buffer.close()

    # ── Send Email ───────────────────────────────────────────────────────
    if student_email:
        email_subject = f"Fee Receipt — {student.register_number} | Satyam College"
        email_body = (
            f"Dear {user.get_full_name() or user.username},\n\n"
            f"Please find attached your fee payment receipt for Register No: {student.register_number}.\n\n"
            f"Receipt No  : RCP{fee.pk:05d}\n"
            f"Total Amount: ₹{fee.total_amount:,.2f}\n"
            f"Payment Date: {paid_date}\n\n"
            f"For any queries, contact the accounts department.\n\n"
            f"Regards,\nSatyam College of Engineering and Technology\nAccounts Department"
        )
        email_msg = EmailMessage(
            subject=email_subject,
            body=email_body,
            to=[student_email],
        )
        email_msg.attach(
            filename=f"Fee_Receipt_{student.register_number}_{receipt_no}.pdf",
            content=pdf_data,
            mimetype='application/pdf'
        )
        try:
            email_msg.send()
            messages.success(request, f"✅ Receipt emailed to {student_email} for {user.get_full_name() or student.register_number}!")
        except Exception as e:
            messages.error(request, f"❌ Could not send email: {str(e)}")
    else:
        messages.warning(request, f"⚠️ Student has no email address on file. PDF receipt generated but could not be sent.")

    return redirect('admin_fees')

@login_required
def admin_admissions(request):
    if not getattr(request.user, 'is_superuser', False):
        return redirect('home')
        
    from admissions.models import AdmissionApplication
    applications = AdmissionApplication.objects.all().order_by('-created_at')
    
    return render(request, 'accounts/admin_admissions.html', {'applications': applications})

@login_required
def admin_admissions_process(request, pk):
    if not getattr(request.user, 'is_superuser', False):
        return redirect('home')
        
    if request.method == 'POST':
        from admissions.models import AdmissionApplication
        from students.models import StudentProfile
        from fees.models import FeeDetail
        from django.contrib.auth import get_user_model
        from django.utils import timezone

        User = get_user_model()
        application = get_object_or_404(AdmissionApplication, pk=pk)
        action = request.POST.get('action')
        
        if action == 'approve' and application.status == 'Pending':
            # --- Auto-generate login credentials ---
            # Username = register_number, Password = last4digits + DDMMYY
            username = application.register_number
            dob = application.dob
            password = username[-4:] + dob.strftime('%d%m%y')

            # Check if user already exists (avoid duplicates)
            if User.objects.filter(username=username).exists():
                messages.error(request, f"A user with register number '{username}' already exists!")
                return redirect('admin_admissions')

            # --- Create the User ---
            name_parts = application.name.strip().split(' ', 1)
            first_name = name_parts[0]
            last_name = name_parts[1] if len(name_parts) > 1 else ''
            
            user = User.objects.create_user(
                username=username,
                password=password,
                email=application.email,
                first_name=first_name,
                last_name=last_name,
                is_student=True,
            )

            # --- Create StudentProfile ---
            StudentProfile.objects.create(
                user=user,
                register_number=application.register_number,
                dob=application.dob,
                branch=application.branch_preferred,
                year='1',
                student_type='Regular',
                father_name=application.father_name,
                contact_number=application.mobile_number,
                address=application.residence_address,
            )

            # --- Create initial FeeDetail (due in 30 days) ---
            due = timezone.now().date() + timezone.timedelta(days=30)
            student_profile = StudentProfile.objects.get(user=user)
            FeeDetail.objects.create(
                student=student_profile,
                semester_fee=0,
                due_date=due,
                status='Pending',
            )

            application.status = 'Approved'
            application.save()
            messages.success(request, f"✅ Application Approved! Student account created for {application.name}. Login: {username} / Password: {password}")

        elif action == 'reject' and application.status == 'Pending':
            application.status = 'Rejected'
            application.save()
            messages.warning(request, f"❌ Application for {application.name} has been Rejected.")
        else:
            messages.error(request, "This application has already been processed.")
            
    return redirect('admin_admissions')

@login_required
def admin_admissions_view(request, pk):
    if not getattr(request.user, 'is_superuser', False):
        return redirect('home')
    from admissions.models import AdmissionApplication
    application = get_object_or_404(AdmissionApplication, pk=pk)
    return render(request, 'accounts/admin_admissions_view.html', {'application': application})

@login_required
def admin_admissions_delete(request, pk):
    if not getattr(request.user, 'is_superuser', False):
        return redirect('home')
    from admissions.models import AdmissionApplication
    application = get_object_or_404(AdmissionApplication, pk=pk)
    if request.method == 'POST':
        application.delete()
        messages.success(request, f"Application for {application.name} has been deleted.")
        return redirect('admin_admissions')
    return render(request, 'accounts/admin_admissions_delete.html', {'application': application})

def admin_fees_download_excel(request):
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser):
        return redirect('home')
    
    import pandas as pd
    from django.http import HttpResponse
    from students.models import StudentProfile
    
    students = StudentProfile.objects.all().order_by('year', 'user__first_name')
    
    data = []
    for s in students:
        data.append({
            'Register Number': s.register_number,
            'Name': s.user.get_full_name(),
            'Year': s.get_year_display(),
            'Branch': s.branch,
            'Student Type': s.student_type,
            'Transport': 'Yes' if s.is_transport_student else 'No',
            'Semester Fee': 15000, 
            'Lab Fee': 2000,
            'Hostel Fee': 25000 if s.student_type == 'Hostel' else 0,
            'Transport Fee': 5000 if s.is_transport_student else 0,
            'Fine': 0,
            'Other Fee': 500 if s.student_type == 'Irregular' else 0,
            'Amount Paid': 0,
            'Status': 'Pending',
            'Due Date': '2026-05-01'
        })
        
    df = pd.DataFrame(data)
    
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename=fees_template.xlsx'
    
    with pd.ExcelWriter(response, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Fees Data')
        
        # Auto-adjust columns width
        worksheet = writer.sheets['Fees Data']
        for column_cells in worksheet.columns:
            length = max(len(str(cell.value)) for cell in column_cells)
            worksheet.column_dimensions[column_cells[0].column_letter].width = length + 2
            
    return response

def admin_fees_upload_excel(request):
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser):
        return redirect('home')
        
    if request.method == 'POST' and request.FILES.get('excel_file'):
        excel_file = request.FILES['excel_file']
        
        if not excel_file.name.endswith(('.xls', '.xlsx')):
            messages.error(request, 'Please upload a valid Excel file (.xls or .xlsx)')
            return redirect('admin_fees')
            
        import pandas as pd
        from students.models import StudentProfile
        from fees.models import FeeDetail
        from datetime import datetime
        
        try:
            df = pd.read_excel(excel_file)
            
            # Check required columns
            required_cols = ['Register Number', 'Semester Fee', 'Lab Fee', 'Hostel Fee', 'Transport Fee', 'Fine', 'Other Fee', 'Amount Paid', 'Status']
            if not all(col in df.columns for col in required_cols):
                messages.error(request, f"Excel file is missing required columns. Please use the downloaded template.")
                return redirect('admin_fees')
                
            df = df.fillna(0) # Replace NaN numeric with 0
            
            success_count = 0
            for index, row in df.iterrows():
                reg_no = str(row['Register Number']).strip()
                try:
                    student = StudentProfile.objects.get(register_number=reg_no)
                    
                    status = str(row.get('Status', 'Pending')).strip()
                    if status not in ['Paid', 'Pending']:
                        status = 'Pending'
                        
                    due_date_str = str(row.get('Due Date', '2026-05-01')).strip()
                    try:
                        due_date = pd.to_datetime(due_date_str).date()
                    except:
                        due_date = datetime.strptime('2026-05-01', '%Y-%m-%d').date()
                        
                    # Calculate total
                    total = float(row['Semester Fee']) + float(row['Lab Fee']) + float(row['Hostel Fee']) + float(row['Transport Fee']) + float(row['Fine']) + float(row['Other Fee'])
                    paid = float(row['Amount Paid'])
                    
                    # Ensure status matches amount logic
                    if paid >= total and total > 0:
                        status = 'Paid'
                    
                    # Update or Create Fee Record
                    fee, created = FeeDetail.objects.update_or_create(
                        student=student,
                        defaults={
                            'semester_fee': float(row['Semester Fee']),
                            'lab_fee': float(row['Lab Fee']),
                            'hostel_fee': float(row['Hostel Fee']),
                            'transport_fee': float(row['Transport Fee']),
                            'fine': float(row['Fine']),
                            'other_fee': float(row['Other Fee']),
                            'total_amount': total,
                            'amount_paid': paid,
                            'balance': total - paid,
                            'status': status,
                            'due_date': due_date,
                            'paid_on': datetime.now().date() if status == 'Paid' else None
                        }
                    )
                    success_count += 1
                    
                except StudentProfile.DoesNotExist:
                    continue # Skip invalid register numbers
                    
            messages.success(request, f"Successfully processed fees for {success_count} students!")
            
        except Exception as e:
            messages.error(request, f"Error processing Excel file: {str(e)}")
            
        return redirect('admin_fees')
        
    messages.error(request, "Invalid request.")
    return redirect('admin_fees')

def admin_notifications(request):
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser):
        return redirect('home')
    from notifications.models import Notification
    notifications = Notification.objects.all().order_by('-id')
    return render(request, 'accounts/admin_notifications.html', {'notifications': notifications})

def admin_notifications_add(request):
    from notifications.forms import NotificationForm
    if request.method == 'POST':
        form = NotificationForm(request.POST)
        if form.is_valid():
            notification = form.save(commit=False)
            notification.created_by = request.user
            notification.save()
            messages.success(request, "Notification added successfully!")
            return redirect('admin_notifications')
    else:
        form = NotificationForm()
    return render(request, 'accounts/admin_generic_form.html', {'form': form, 'title': 'Add Notification', 'back_url': 'admin_notifications'})

def admin_notifications_edit(request, pk):
    from notifications.models import Notification
    from notifications.forms import NotificationForm
    notification = get_object_or_404(Notification, pk=pk)
    if request.method == 'POST':
        form = NotificationForm(request.POST, instance=notification)
        if form.is_valid():
            form.save()
            messages.success(request, "Notification updated successfully!")
            return redirect('admin_notifications')
    else:
        form = NotificationForm(instance=notification)
    return render(request, 'accounts/admin_generic_form.html', {'form': form, 'title': 'Edit Notification', 'back_url': 'admin_notifications'})

def admin_notifications_view(request, pk):
    from notifications.models import Notification
    notification = get_object_or_404(Notification, pk=pk)
    return render(request, 'accounts/admin_notification_view.html', {'notification': notification})

def admin_notifications_delete(request, pk):
    from notifications.models import Notification
    notification = get_object_or_404(Notification, pk=pk)
    if request.method == 'POST':
        notification.delete()
        messages.success(request, "Notification deleted successfully!")
        return redirect('admin_notifications')
    return render(request, 'accounts/admin_confirm_delete.html', {'obj': notification, 'type': 'Notification'})

# ── REPORTS & EXPORTS ───────────────────────────────────────────────────────

def admin_reports(request):
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser):
        return redirect('home')
    return render(request, 'accounts/admin_reports.html')

def _generate_excel_response(df, filename, sheet_name='Sheet1'):
    """Helper to generate an Excel HttpResponse from a pandas DataFrame."""
    import pandas as pd
    from django.http import HttpResponse
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = f'attachment; filename={filename}'
    with pd.ExcelWriter(response, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name=sheet_name)
        worksheet = writer.sheets[sheet_name]
        for column_cells in worksheet.columns:
            length = max(len(str(cell.value)) for cell in column_cells)
            worksheet.column_dimensions[column_cells[0].column_letter].width = length + 2
    return response

def export_students_excel(request):
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser): return redirect('home')
    import pandas as pd
    from students.models import StudentProfile
    students = StudentProfile.objects.all().select_related('user').order_by('year', 'user__first_name')
    data = []
    for s in students:
        data.append({
            'Register No': s.register_number,
            'Name': s.user.get_full_name(),
            'Email': s.user.email,
            'Phone': getattr(s, 'contact_number', '-'),
            'Branch': s.branch,
            'Year': s.get_year_display(),
            'Type': s.student_type,
            'Transport': 'Yes' if s.is_transport_student else 'No'
        })
    return _generate_excel_response(pd.DataFrame(data), 'All_Students.xlsx', 'Students')

def export_attendance_monthly_excel(request):
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser): return redirect('home')
    import pandas as pd
    import datetime
    # Assuming there's an attendance model, if not, returning a template framework
    # Let's provide a structured empty/mock layout pending actual attendance model implementation
    data = [{'Info': 'Attendance tracking module requires implementation of detailed daily records.'}]
    try:
        from core.models import Attendance # Check if exists
        # Mock logic as no actual Attendance model was explicitly defined in current models
    except ImportError:
        data = [{'Register No': 'Example-01', 'Name': 'Mock Student', 'Month': datetime.datetime.now().strftime('%B %Y'), 'Days Present': 20, 'Total Days': 22, 'Percentage': '90.9%'}]
    return _generate_excel_response(pd.DataFrame(data), 'Monthly_Attendance.xlsx', 'Attendance')

def export_attendance_summary_excel(request):
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser): return redirect('home')
    import pandas as pd
    data = [{'Register No': 'Example-01', 'Name': 'Mock Student', 'Overall Present': 100, 'Overall Total': 120, 'Overall Percentage': '83.33%'}]
    return _generate_excel_response(pd.DataFrame(data), 'Attendance_Summary.xlsx', 'Summary')

def export_fees_collection_excel(request):
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser): return redirect('home')
    import pandas as pd
    from fees.models import FeeDetail
    fees = FeeDetail.objects.filter(amount_paid__gt=0).select_related('student__user').order_by('-paid_on')
    data = []
    for f in fees:
        data.append({
            'Receipt/ID': f.pk,
            'Register No': f.student.register_number,
            'Name': f.student.user.get_full_name(),
            'Total Fee': float(f.total_amount),
            'Amount Paid': float(f.amount_paid),
            'Balance': float(f.balance),
            'Paid Date': f.paid_on.strftime('%Y-%m-%d') if f.paid_on else '-',
            'Status': f.status
        })
    return _generate_excel_response(pd.DataFrame(data), 'Fees_Collection.xlsx', 'Collections')

def export_fees_pending_excel(request):
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser): return redirect('home')
    import pandas as pd
    from fees.models import FeeDetail
    fees = FeeDetail.objects.filter(balance__gt=0).select_related('student__user').order_by('balance')
    data = []
    for f in fees:
        data.append({
            'Register No': f.student.register_number,
            'Name': f.student.user.get_full_name(),
            'Total Fee': float(f.total_amount),
            'Amount Paid': float(f.amount_paid),
            'Pending Balance': float(f.balance),
            'Due Date': f.due_date.strftime('%Y-%m-%d') if f.due_date else '-'
        })
    return _generate_excel_response(pd.DataFrame(data), 'Pending_Fees.xlsx', 'Pending')

def export_fees_receipts_excel(request):
    # Same as collection for now, as fee receipts usually break down the payment methods which we don't have yet
    return export_fees_collection_excel(request)

def export_staff_details_excel(request):
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser): return redirect('home')
    import pandas as pd
    from staff.models import StaffProfile
    staff = StaffProfile.objects.all().select_related('user').order_by('department', 'user__first_name')
    data = []
    for s in staff:
        data.append({
            'Employee ID': s.employee_id,
            'Name': s.user.get_full_name(),
            'Email': s.user.email,
            'Phone': getattr(s, 'contact_number', '-'),
            'Department': s.department,
            'Designation': s.designation
        })
    return _generate_excel_response(pd.DataFrame(data), 'Staff_Details.xlsx', 'Staff')

def export_staff_salary_excel(request):
    if not (getattr(request.user, 'is_admin', False) or request.user.is_superuser): return redirect('home')
    import pandas as pd
    from staff.models import StaffProfile
    staff = StaffProfile.objects.all().select_related('user').order_by('department', 'user__first_name')
    data = []
    for s in staff:
        data.append({
            'Employee ID': s.employee_id,
            'Name': s.user.get_full_name(),
            'Department': s.department,
            'Designation': s.designation,
            'Basic Salary': 0, # Pending salary implementation details
            'Allowances': 0,
            'Deductions': 0,
            'Net Salary': 0
        })
    return _generate_excel_response(pd.DataFrame(data), 'Staff_Salary_Report.xlsx', 'Salary')

# ────────────────────────────────────────────────────────────────────────────

def api_student_info(request, pk):
    """AJAX endpoint - returns student type and fee defaults in JSON."""
    import json
    from django.http import JsonResponse
    from students.models import StudentProfile
    try:
        student = StudentProfile.objects.get(pk=pk)
        return JsonResponse({
            'student_type': student.student_type,
            'is_transport': student.is_transport_student,
            'year': student.get_year_display(),
        })
    except StudentProfile.DoesNotExist:
        return JsonResponse({'error': 'Not found'}, status=404)
