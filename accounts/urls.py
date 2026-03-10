from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard_redirect, name='dashboard'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin-dashboard/students/', views.admin_students, name='admin_students'),
    path('admin-dashboard/students/add/', views.admin_students_add, name='admin_students_add'),
    path('admin-dashboard/students/view/<int:pk>/', views.admin_students_view, name='admin_students_view'),
    path('admin-dashboard/students/edit/<int:pk>/', views.admin_students_edit, name='admin_students_edit'),
    path('admin-dashboard/students/delete/<int:pk>/', views.admin_students_delete, name='admin_students_delete'),
    
    path('admin-dashboard/staff/', views.admin_staff, name='admin_staff'),
    path('admin-dashboard/staff/add/', views.admin_staff_add, name='admin_staff_add'),
    path('admin-dashboard/staff/view/<int:pk>/', views.admin_staff_view, name='admin_staff_view'),
    path('admin-dashboard/staff/edit/<int:pk>/', views.admin_staff_edit, name='admin_staff_edit'),
    path('admin-dashboard/staff/delete/<int:pk>/', views.admin_staff_delete, name='admin_staff_delete'),
    
    path('admin-dashboard/courses/', views.admin_courses, name='admin_courses'),
    path('admin-dashboard/courses/add/', views.admin_courses_add, name='admin_courses_add'),
    path('admin-dashboard/courses/view/<int:pk>/', views.admin_courses_view, name='admin_courses_view'),
    path('admin-dashboard/courses/edit/<int:pk>/', views.admin_courses_edit, name='admin_courses_edit'),
    path('admin-dashboard/courses/delete/<int:pk>/', views.admin_courses_delete, name='admin_courses_delete'),
    
    path('admin-dashboard/fees/', views.admin_fees, name='admin_fees'),
    path('admin-dashboard/fees/add/', views.admin_fees_add, name='admin_fees_add'),
    path('admin-dashboard/fees/view/<int:pk>/', views.admin_fees_view, name='admin_fees_view'),
    path('admin-dashboard/fees/edit/<int:pk>/', views.admin_fees_edit, name='admin_fees_edit'),
    path('admin-dashboard/fees/delete/<int:pk>/', views.admin_fees_delete, name='admin_fees_delete'),
    path('admin-dashboard/fees/download-excel/', views.admin_fees_download_excel, name='admin_fees_download_excel'),
    path('admin-dashboard/fees/upload-excel/', views.admin_fees_upload_excel, name='admin_fees_upload_excel'),
    
    path('admin-dashboard/notifications/', views.admin_notifications, name='admin_notifications'),
    path('admin-dashboard/notifications/add/', views.admin_notifications_add, name='admin_notifications_add'),
    path('admin-dashboard/notifications/view/<int:pk>/', views.admin_notifications_view, name='admin_notifications_view'),
    path('admin-dashboard/notifications/edit/<int:pk>/', views.admin_notifications_edit, name='admin_notifications_edit'),
    path('admin-dashboard/notifications/delete/<int:pk>/', views.admin_notifications_delete, name='admin_notifications_delete'),
    
    # Admissions
    path('admin-dashboard/admissions/', views.admin_admissions, name='admin_admissions'),
    path('admin-dashboard/admissions/process/<int:pk>/', views.admin_admissions_process, name='admin_admissions_process'),
    path('admin-dashboard/admissions/view/<int:pk>/', views.admin_admissions_view, name='admin_admissions_view'),
    path('admin-dashboard/admissions/delete/<int:pk>/', views.admin_admissions_delete, name='admin_admissions_delete'),
    
    # Reports
    path('admin-dashboard/reports/', views.admin_reports, name='admin_reports'),
    path('admin-dashboard/reports/export-students/', views.export_students_excel, name='export_students_excel'),
    path('admin-dashboard/reports/export-attendance-monthly/', views.export_attendance_monthly_excel, name='export_attendance_monthly_excel'),
    path('admin-dashboard/reports/export-attendance-summary/', views.export_attendance_summary_excel, name='export_attendance_summary_excel'),
    path('admin-dashboard/reports/export-fees-collection/', views.export_fees_collection_excel, name='export_fees_collection_excel'),
    path('admin-dashboard/reports/export-fees-pending/', views.export_fees_pending_excel, name='export_fees_pending_excel'),
    path('admin-dashboard/reports/export-fees-receipts/', views.export_fees_receipts_excel, name='export_fees_receipts_excel'),
    path('admin-dashboard/reports/export-staff-details/', views.export_staff_details_excel, name='export_staff_details_excel'),
    path('admin-dashboard/reports/export-staff-salary/', views.export_staff_salary_excel, name='export_staff_salary_excel'),
    
    # Fee Receipt
    path('admin-dashboard/fees/send-receipt/<int:pk>/', views.admin_fees_send_receipt, name='admin_fees_send_receipt'),
    
    path('api/student-info/<int:pk>/', views.api_student_info, name='api_student_info'),
]
