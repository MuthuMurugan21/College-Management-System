from django.urls import path
from . import views

urlpatterns = [
    path('export/students/', views.export_students_excel, name='export_students_excel'),
    path('export/fees/collection/', views.export_fees_collection_excel, name='export_fees_collection_excel'),
    path('export/fees/pending/', views.export_fees_pending_excel, name='export_fees_pending_excel'),
    path('export/fees/receipts/', views.export_fees_receipts_excel, name='export_fees_receipts_excel'),
    path('generate/id-card/', views.generate_id_card_pdf, name='generate_id_card'),
    path('generate/bonafide/', views.generate_bonafide_pdf, name='generate_bonafide'),
]
