from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .models import Doctor,Patient,Appointment

from django.shortcuts import render
from .models import Doctor, Appointment

def index(request):

    appointments = Appointment.objects.all().order_by('-date')[:10]

    return render(request,'index.html',{'appointments':appointments})
def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request,'doctor_list.html',{'doctors':doctors})

def patient_list(request):
    patients = Patient.objects.all()
    return render(request,'patient_list.html',{'patients':patients})

def appointment_list(request):
    appointments = Appointment.objects.all()
    return render(request,'appointment.html',{'appointments':appointments})
from django.shortcuts import render
from .models import Doctor, Patient, Appointment

from django.shortcuts import render
from .models import Doctor, Patient, Appointment

from django.shortcuts import render
from .models import Doctor, Patient, Appointment


def dashboard(request):
    doctors = Doctor.objects.count()
    patients = Patient.objects.count()
    appointments = Appointment.objects.count()

    context = {
        'doctors': doctors,
        'patients': patients,
        'appointments': appointments
    }

    return render(request, 'dashboard.html', context)


from .forms import PatientForm,AppointmentForm

def add_patient(request):

    form = PatientForm()

    if request.method == 'POST':
        form = PatientForm(request.POST)

        if form.is_valid():
            form.save()

    return render(request,'add_patient.html',{'form':form})
def book_appointment(request):

    form = AppointmentForm()

    if request.method == 'POST':
        form = AppointmentForm(request.POST)

        if form.is_valid():
            form.save()

    return render(request,'book_appointment.html',{'form':form})
def doctor_cards(request):
    doctors = Doctor.objects.all()
    return render(request,'doctor_cards.html',{'doctors':doctors})
from django.http import JsonResponse
from .models import Appointment

def appointment_notifications(request):

    appointments = Appointment.objects.order_by('-id')[:5]

    data = []

    for a in appointments:
        data.append({
            "patient": a.patient.name,
            "doctor": a.doctor.name,
            "date": a.date.strftime("%Y-%m-%d")
        })

    return JsonResponse({"appointments": data})
from django.shortcuts import render, redirect
from .forms import ReportForm
from .models import MedicalReport

def upload_report(request):

    form = ReportForm()

    if request.method == "POST":

        form = ReportForm(request.POST, request.FILES)

        if form.is_valid():

            form.save()

            return redirect('upload_report')

    reports = MedicalReport.objects.all()

    return render(request,'upload_report.html',{
        'form':form,
        'reports':reports
    })
from .forms import ScheduleForm
from .models import DoctorSchedule

def doctor_schedule(request):

    form = ScheduleForm()

    if request.method == "POST":

        form = ScheduleForm(request.POST)

        if form.is_valid():

            form.save()

    schedules = DoctorSchedule.objects.all()

    return render(request,'doctor_schedule.html',{
        'form':form,
        'schedules':schedules
    })
from django.shortcuts import render
from django.http import JsonResponse

# open chatbot page
def chatbot_page(request):
    return render(request, "chatbot.html")


# chatbot API response
from django.http import JsonResponse
from .models import Doctor, Appointment, DoctorSchedule

def chatbot_api(request):

    msg = request.GET.get('msg')

    if not msg:
        return JsonResponse({"reply":"Hello! Ask about doctors, appointments, or services."})

    msg = msg.lower()

    # Doctor availability
    if "doctor availability" in msg or "available doctor" in msg:

        schedules = DoctorSchedule.objects.all()

        if schedules:
            reply = "Available doctors:<br>"
            for s in schedules:
                reply += f"{s.doctor.name} - {s.day} ({s.start_time}-{s.end_time})<br>"
        else:
            reply = "No doctor schedule available."

    # Appointment status
    elif "appointment" in msg or "my appointment" in msg:

        appointments = Appointment.objects.all().order_by('-date')[:3]

        if appointments:
            reply = "Recent appointments:<br>"
            for a in appointments:
                reply += f"{a.patient.name} with Dr.{a.doctor.name} on {a.date}<br>"
        else:
            reply = "No appointments found."

    # Hospital services
    elif "services" in msg or "hospital services" in msg:

        reply = """
        Our hospital services include:<br>
        🧑‍⚕️ Doctor Consultation<br>
        📅 Appointment Booking<br>
        📋 Patient Management<br>
        📁 Medical Report Upload<br>
        🤖 AI Medical Assistant
        """

    # Doctor search
    elif "doctor" in msg:

        doctors = Doctor.objects.all()

        if doctors:
            reply = "Our doctors:<br>"
            for d in doctors:
                reply += f"Dr. {d.name} - {d.specialization}<br>"
        else:
            reply = "No doctors available."

    else:
        reply = "Sorry, I didn't understand. Try asking about doctors, appointments, or services."

    return JsonResponse({"reply": reply})