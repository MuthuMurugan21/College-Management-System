from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import AdmissionForm

def admission_page(request):
    if request.method == 'POST':
        form = AdmissionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your admission application has been submitted successfully!")
            return redirect('home')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = AdmissionForm()
        
    return render(request, 'admissions/admission.html', {'form': form})
