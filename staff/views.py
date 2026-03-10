from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from attendance.models import LeaveRequest

@login_required
def staff_dashboard(request):
    if not getattr(request.user, 'is_staff_member', False):
        return redirect('home')
        
    try:
        profile = request.user.staff_profile
    except:
        return redirect('home')
        
    leave_requests = LeaveRequest.objects.filter(status='Pending')
    
    if request.method == 'POST':
        action = request.POST.get('action')
        req_id = request.POST.get('request_id')
        req = LeaveRequest.objects.get(id=req_id)
        if action == 'accept':
            req.status = 'Accepted'
        elif action == 'reject':
            req.status = 'Rejected'
            from fees.models import FeeDetail
            FeeDetail.objects.create(
                student=req.student,
                fine=100.00,
                due_date=req.to_date,
                status='Pending'
            )
        req.reviewed_by = profile
        req.save()
        return redirect('staff_dashboard')
        
    context = {
        'profile': profile,
        'leave_requests': leave_requests,
    }
    return render(request, 'staff/dashboard.html', context)
