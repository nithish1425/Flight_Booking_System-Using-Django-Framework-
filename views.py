from django.shortcuts import render,redirect,HttpResponse
from .models import reg,log,FlightSchedule,travel,confrimflight
from django.contrib import messages

def register(request):
    if request.method == 'POST':
        fname=request.POST.get("FirstName")
        lname=request.POST.get("LastName")
        pno=request.POST.get("PhoneNumber")
        dateofbirth=request.POST.get("DateOfBirth")
        email=request.POST.get("Email")
        passw=request.POST.get("Password")
        cpass=request.POST.get("ConfrimPassword")

        if reg.objects.filter(Email=email).exists():
            messages.error(request,"Email ID is already Exists")
            return('loging')

        reg.objects.create(
            firstname=fname,
            lastname=lname,
            phonenumber=pno,
            dob=dateofbirth,
            Email=email,
            password=passw,
            cpassword=cpass,
        )
        messages.success(request,"Successfully Register")
        return redirect("register")
    return render(request,"reg.html")


def loging(request):
    if request.method == 'POST':
        E_mail=request.POST.get("email")
        Passw=request.POST.get("password")

        user=reg.objects.filter(Email=E_mail,password=Passw).first()
        if user:
            return render(request,"mainpage.html",{"username":user.firstname})
        else:
           messages.error(request,"invalid User..!")
           return redirect("loging")
    return render(request,"login.html")

    
def flight(request):
    if request.method == 'POST':

        departure = request.POST.get("Departure")
        arrival = request.POST.get("Arrival")
        depart_time = request.POST.get("depart-time")
        return_time = request.POST.get("return-time")

        # Save data into FlightSchedule table
        FlightSchedule.objects.create(
            departure_airport = departure,
            arrival_airport = arrival,
            departing_date = depart_time,
            returning_date = return_time
        )

        return redirect("travel_book")   # or redirect to another page

    return render(request, "flightschedules.html")

def travel_book(request):
    if request.method == 'POST':
        trip_choice = request.POST.get("trip_choice")
        depature = request.POST.get("depature")
        destination = request.POST.get("destination")
        time = request.POST.get("time")

        travel.objects.create(
            trip_choice=trip_choice,
            depature=depature,
            destination=destination,
            time=time,
        )

        return redirect("confirm_flight")  # Must match URL name

    return render(request, "travel.html")

    


def confrim_flight(request):
    if request.method == 'POST':
        Name=request.POST.get("Name")
        Gender=request.POST.get("Gender")
        d_o_b=request.POST.get("Date Of Birth")
        nationality=request.POST.get("Nationality")
        email=request.POST.get("email")
        phoneno=request.POST.get("phone_no")

        confrimflight.objects.create(
            name=Name,
            gender=Gender,
            dob=d_o_b,
            national=nationality,
            Email=email,
            phone=phoneno,

        )
        return redirect("confrimflight.html")
    return render(request,"confrimflight.html")
    
def mainpage(request):
    return render(request,"mainpage.html")
        

