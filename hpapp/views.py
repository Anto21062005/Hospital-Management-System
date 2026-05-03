from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse

from rest_framework.response import Response

from .models import*
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout

#index page

def index(request):
    return render(request,"index.html")

#doctor details page

def dr_details(request):
    if request.method=='POST':
        name=request.POST.get('dname')
        specialization=request.POST.get('dspecialization')
        phone=request.POST.get('dphone')
        email=request.POST.get('demail')
        experience=request.POST.get('dexperience')
        consultation_fee=request.POST.get('dconsultation_fee')
        Available_time=request.POST.get('davailable_time')
        data=Doctor.objects.create(name=name,
                                   specialization=specialization,
                                   phone=phone,
                                   email=email,
                                   experience=experience,
                                   consultation_fee=consultation_fee,
                                   Available_time=Available_time)
        data.save()
        return HttpResponse("Data send successfully")
    else:
        return render(request,'dr_details.html')

#admin login

def log(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')
            
        else:
            return HttpResponse("invalid")
    else:
        return render(request, "login.html")
    
#admin logout

def user_logout(request):
    logout(request)
    return render(request,'login.html')

#home page

def home(request):
    return render(request,'home.html')

#about page

def about(request):
    return render(request,'about.html')

#Doctor page

def doctors(request):
    return render(request,'doctors.html')

#dashboard page

def dashboard(request):
    return render(request,'dashboard.html')

#service page

def service(request):
    return render(request,'service.html')

#contact page

def contact(request):
    return render(request,'contact.html')

#patient page for booking appointments

def patient(request):

    if request.method == "POST":
        name = request.POST.get('name')
        age = request.POST.get('age')
        gender = request.POST.get('gender')
        phone = request.POST.get('phone')
        blood = request.POST.get('blood')
        date = request.POST.get('date')
        disease = request.POST.get('disease')

        doctor_id = request.POST.get('doctor')
        doctor = Doctor.objects.filter(id=doctor_id).first()

        if not doctor:
            return HttpResponse("Doctor not found ❌")

        Patient.objects.create(
            name=name,
            age=age,
            gender=gender,
            phone=phone,
            blood=blood,
            date=date,
            disease=disease,
            doctor=doctor
        )

        return redirect('appointments')

    else:
        doctors = Doctor.objects.all()
        return render(request, 'patient.html', {'doctors': doctors})
    
#Appointments

import datetime

def appointments(request):
    if request.method == "POST":
        Patient_name = request.POST.get('Patient_name')
        dr_name = request.POST.get('doctor')   # get doctor name
        date = request.POST.get('date')
        times = datetime.datetime.now().time()
        status = request.POST.get('status')

        if not dr_name:
            return HttpResponse("Doctor not selected ❌")

        Appointments.objects.create(
            Patient_name=Patient_name,
            dr_name=dr_name,   # ✅ matches model
            date=date,
            time=times,
            status=status
        )

        return redirect("success")

    else:
        doctors = Doctor.objects.all()
        return render(request, 'appointments.html', {'doctors': doctors})

#medicine page

def medicine(request):
    if request.method=="POST":
        name=request.POST.get('name')
      
        price=request.POST.get('price')
        qty=request.POST.get('qty')
        exp_date=request.POST.get('exp_date')
        category=request.POST.get('category')
        medicine=Medicine.objects.create(
            name=name,
           
            price=price,
            qty=qty,
            exp_date=exp_date,
            category=category,
        )
        medicine.save()
        return redirect("billing")
    else:
        return render(request,'medicine.html')
    
#billing Page 

def billing(request):
    if request.method=="POST":
        patient_id=request.POST.get('patient_id')
        patient_name=request.POST.get('patient_name')
        room_charges=request.POST.get('room_charges')
        medicine_charges=request.POST.get('medicine_charges')
        dr_fee=request.POST.get('dr_fee')
        tot_amount=request.POST.get('tot_amount')
        payment_status=request.POST.get('payment_status')
        bill=Billing.objects.create(
            patient_id=patient_id,
            patient_name=patient_name,
            room_charges=room_charges,
            medicine_charges=medicine_charges,
            dr_fee=dr_fee,
            tot_amount=tot_amount,
            payment_status=payment_status
        )
        bill.save()
        return HttpResponse(request,"Get Well Zoon")
    else:
        return render(request,'billing.html')
    
#Success msg appear when booking appointments
    
def success(request):
    return render(request,'success.html')

#user register

def user_register(request):
    if request.method == "POST":
        name = request.POST.get("name")
        father_name = request.POST.get("father_name")
        email = request.POST.get("email")
     
        phone = request.POST.get("phone")

        username = request.POST.get("username")
        password = request.POST.get("password")

        if not email or not password:
            messages.error(request, "All fields are required.")
            return redirect('user_register')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists!")
            return redirect("user_register")

        try:
            data = User_register.objects.create(name=name,father_name=father_name,email=email,phone=phone,username=username, password=password)
            data.save()
            data1=User.objects.create_user(email=email,username=username,password=password)
            data1.save()

            messages.success(request, "User created successfully")
            return redirect("user_log")
        except Exception as e:
            messages.error(request, f"Error: {e}")
            return redirect("user_register")

    return render(request, "user_register.html")

#user login

def user_log(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)  
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password")
            return redirect('user_log')
    else:
        return render(request, "user_login.html")
    
#medicine login
    
def medicine_log(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)  
            return redirect('medicine')
        else:
            messages.error(request, "Invalid username or password")
            return redirect('user_log')
    else:
        return render(request, "user_login.html")


# Doctor page Show

def doctor1(request):
    item=Doctor.objects.all()
    return render(request,'doctor1.html',{'items':item})

#update doctor

from django.shortcuts import get_object_or_404, render, redirect

def dr_edit(request, id):
    data = get_object_or_404(Doctor, id=id)

    if request.method == "POST":
        data.name = request.POST.get('name')
        data.specialization = request.POST.get('specialization')
        data.phone = request.POST.get('phone')
        data.email = request.POST.get('email')
        data.experience = request.POST.get('experience')
        data.consultation_fee = request.POST.get('consultation_fee')
        data.available_time = request.POST.get('available_time')  # fixed

        data.save()
        return redirect('doctor1')

    return render(request, 'dr_edit.html', {'data': data})

#delete Doctor

def dr_del(request,id):
    datas=get_object_or_404(Doctor,id=id)
    if request.method=="POST":
        datas.delete()
        return redirect('doctor1')
    else:
        return render(request,'dr_del.html',{'data':datas})

#Patient Page Show

def patient1(request):
    item=Patient.objects.all()
    return render(request,'patient1.html',{'items':item})

#patient update


def patient_edit(request, id):
    data = get_object_or_404(Patient, id=id)

    if request.method == "POST":
        data.name = request.POST.get('name')
        data.age = request.POST.get('age')
        data.gender = request.POST.get('gender')
        data.phone = request.POST.get('phone')
        data.blood = request.POST.get('blood')
        data.date = request.POST.get('date')
        data.disease = request.POST.get('disease')

        doctor_id = request.POST.get('doctor')
        if doctor_id:
            doctor = Doctor.objects.filter(id=doctor_id).first()
            if doctor:
                data.doctor = doctor

        data.save()
        return redirect('patient1')

    doctors = Doctor.objects.all()
    return render(request, 'patient_edit.html', {
        'data': data,
        'doctors': doctors
    })

#delete Patient

def patient_del(request,id):
    datas=get_object_or_404(Patient,id=id)
    if request.method=="POST":
        datas.delete()
        return redirect('patient1')
    else:
        return render(request,'patient_del.html',{'data':datas})

#Appointment page show

def appointments1(request):
    item=Appointments.objects.all()
    return render(request,'appointments1.html',{'items':item})

#update appointments

def ap_edit(request,id):
    data = Appointments.objects.get(id=id)

    if request.method == "POST":
        data.Patient_name = request.POST.get('patient_name')
        data.dr_name = request.POST.get('dr_name')
       
        data.status = request.POST.get('status')
        data.save()
        return redirect('appointments1')

    return render(request, 'ap_edit.html', {'data': data})


#Medicine page show

def medicine1(request):
    item=Medicine.objects.all()
    return render(request,'medicine1.html',{'items':item})


#billing page delete

def medicine_del(request,id):
    datas=get_object_or_404(Medicine,id=id)
    if request.method=="POST":
        datas.delete()
        return redirect('medicine1')
    else:
        return render(request,'medicine_del.html',{'data':datas})
    

#billing page show

def billing1(request):
    item=Billing.objects.all()
    return render(request,'billing1.html',{'items':item})

#register page show

def register1(request):
    item=User_register.objects.all()
    return render(request,'register1.html',{'items':item})

#delete register page

def reg_del(request,id):
    datas=get_object_or_404(User_register,id=id)
    if request.method=="POST":
        datas.delete()
        return redirect('register1')
    else:
        return render(request,'reg_del.html',{'data':datas})
    

 #delete billing page

def bill_del(request,id):
    datas=get_object_or_404(Billing,id=id)
    if request.method=="POST":
        datas.delete()
        return redirect('billing1')
    else:
        return render(request,'bill_del.html',{'data':datas})
    

#appointmnets delete

def app_del(request,id):
    datas=get_object_or_404(Appointments,id=id)
    if request.method=="POST":
        datas.delete()
        return redirect('appointments1')
    else:
        return render(request,'app_del.html',{'data':datas})
    



from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import PatientSerializers, DoctorSerializers, MedicineSerializers,BillingSerializers,User_registerSerializers
from .models import Patient, Doctor, Medicine,Billing,User_register

# GET all patients
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

#GET patients

@api_view(['GET'])
def get_patients(request, id=None):
    if id:
        try:
            patient = Patient.objects.get(id=id)
            serializer = PatientSerializers(patient)
            return Response(serializer.data)
        except Patient.DoesNotExist:
            return Response({"error": "Patient not found"}, status=404)
    else:
        patients = Patient.objects.all()
        serializer = PatientSerializers(patients, many=True)
        return Response(serializer.data)

# GET doctor

@api_view(['GET'])
def get_doctors(request, id=None):
    if id:
        try:
            doctor = Doctor.objects.get(id=id)
            serializer = DoctorSerializers(doctor)
            return Response(serializer.data)
        except Doctor.DoesNotExist:
            return Response({"error": "Doctor not found"}, status=404)
    else:
        doctors = Doctor.objects.all()
        serializer = DoctorSerializers(doctors, many=True)
        return Response(serializer.data)



# GET medicines
@api_view(['GET'])
def get_medicines(request, id=None):
    if id:
        try:
            medicine = Medicine.objects.get(id=id)
            serializer = MedicineSerializers(medicine)
            return Response(serializer.data)
        except Medicine.DoesNotExist:
            return Response({"error": "Medicine not found"}, status=404)
    else:
        medicines = Medicine.objects.all()
        serializer = MedicineSerializers(medicines, many=True)
        return Response(serializer.data)

# GET billing 

@api_view(['GET'])
def get_billing(request, id=None):
    if id:
        try:
            bill = Billing.objects.get(id=id)
            serializer = BillingSerializers(bill)
            return Response(serializer.data)
        except Billing.DoesNotExist:
            return Response({"error": "Billing not found"}, status=404)
    else:
        bills = Billing.objects.all()
        serializer = BillingSerializers(bills, many=True)
        return Response(serializer.data)

#GET user_register

@api_view(['GET'])
def get_userregister(request, id=None):
    if id:
        try:
            user = User_register.objects.get(id=id)
            serializer = User_registerSerializers(user)
            return Response(serializer.data)
        except User_register.DoesNotExist:
            return Response({"error": "User not found"}, status=404)
    else:
        users = User_register.objects.all()
        serializer = User_registerSerializers(users, many=True)
        return Response(serializer.data)
    

    #dashboard

from .models import Doctor, Patient, Appointments, Medicine, Billing, User_register

def dashboard(request):
    context = {
        'doctor_count': Doctor.objects.count(),
        'patient_count': Patient.objects.count(),
        'appointment_count': Appointments.objects.count(),
        'medicine_count': Medicine.objects.count(),
        'billing_count': Billing.objects.count(),
        'registration_count': User_register.objects.count(),
    }
    return render(request, 'dashboard.html', context)


        


    



    

