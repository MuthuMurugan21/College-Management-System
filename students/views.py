from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from attendance.models import AttendanceRecord, LeaveRequest

@login_required
def student_dashboard(request):
    if not getattr(request.user, 'is_student', False):
        return redirect('home')
        
    try:
        profile = request.user.student_profile
    except:
        return redirect('home')
        
    total_days = AttendanceRecord.objects.filter(student=profile).count()
    present_days = AttendanceRecord.objects.filter(student=profile, status='Present').count()
    attendance_percentage = round((present_days / total_days * 100), 2) if total_days > 0 else 0
    
    fees = profile.fees.all()
    marks = profile.marks.all()
    
    if request.method == 'POST' and 'leave_request' in request.POST:
        from_date = request.POST.get('from_date')
        to_date = request.POST.get('to_date')
        reason = request.POST.get('reason')
        LeaveRequest.objects.create(student=profile, from_date=from_date, to_date=to_date, reason=reason)
        return redirect('student_dashboard')
        
    leave_requests = profile.leave_requests.all().order_by('-id')
    
    context = {
        'profile': profile,
        'attendance_percentage': attendance_percentage,
        'fees': fees,
        'marks': marks,
        'leave_requests': leave_requests,
    }
    return render(request, 'students/dashboard.html', context)
