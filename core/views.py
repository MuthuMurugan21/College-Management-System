from django.shortcuts import render
from .models import Course, GalleryImage
from notifications.models import Notification

def home(request):
    notifications = Notification.objects.filter(target_audience__in=['All', 'Student']).order_by('-created_at')[:5]
    return render(request, 'core/home.html', {'notifications': notifications})

def about(request):
    return render(request, 'core/about.html')

def department(request):
    courses = Course.objects.all()
    return render(request, 'core/department.html', {'courses': courses})

def gallery(request):
    images = GalleryImage.objects.all()
    return render(request, 'core/gallery.html', {'images': images})

def contact(request):
    if request.method == 'POST':
        # Here you would typically handle form submission
        # For now, we'll just return a success message or re-render
        return render(request, 'core/contact.html', {'success': True})
    return render(request, 'core/contact.html')
