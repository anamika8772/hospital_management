from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('doctors/',views.doctor_list,name='doctors'),
    path('patients/',views.patient_list,name='patients'),
    path('appointments/',views.appointment_list,name='appointments'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('', views.index, name='index'),
    path('add_patient/', views.add_patient, name='add_patient'),
    path('book_appointment/', views.book_appointment, name='book_appointment'),
    path('doctors/cards/', views.doctor_cards, name='doctor_cards'),
    path('notifications/', views.appointment_notifications, name='notifications'),
    path('upload_report/',views.upload_report,name='upload_report'),
    path('doctor_schedule/',views.doctor_schedule,name='doctor_schedule'),
    path('chatbot/', views.chatbot_page, name='chatbot'),
    path('chatbot-api/', views.chatbot_api, name='chatbot_api'),





]
