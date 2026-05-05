from django.shortcuts import render, redirect
from .models import Department
from .models import Doctor
from .models import Booking
from .models import ContactInfo

# Create your views here.
def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def departments(request):
    deps = Department.objects.all()
    return render(request, 'departments.html', {'deps': deps})

def doctors(request):
    docs = Doctor.objects.all()
    return render(request, 'doctors.html', {'docs': docs})

def bookings(request):
    docs = Doctor.objects.all()

    if request.method == "POST":
        patient_name = request.POST.get('patient_name')
        phone_number = request.POST.get('phone_number')
        email = request.POST.get('email')
        doctor_id = request.POST.get('doctor')
        booking_date = request.POST.get('booking_date')

        if doctor_id:
            doctor = Doctor.objects.get(id=doctor_id)
            Booking.objects.create(
                patient_name=patient_name, 
                phone_number=phone_number,  
                email=email, doctor=doctor, 
                booking_date=booking_date)
            return redirect('booking')
    return render(request, 'bookings.html', {'docs':docs})
    
def contact(request):
    contact_data = ContactInfo.objects.all()
    return render(request, 'contact.html', {'contact_data': contact_data})