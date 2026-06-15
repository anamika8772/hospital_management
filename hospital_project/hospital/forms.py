from django import forms
from .models import Patient

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = '__all__'
from .models import Appointment

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = '__all__'
from django import forms
from .models import MedicalReport

class ReportForm(forms.ModelForm):

    class Meta:
        model = MedicalReport
        fields = ['patient','report_name','report_file']
from .models import DoctorSchedule

class ScheduleForm(forms.ModelForm):

    class Meta:
        model = DoctorSchedule
        fields = ['doctor','day','start_time','end_time']