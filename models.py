from django.db import models

class log(models.Model):
    Email=models.EmailField(max_length=50)
    password=models.CharField(max_length=50)  

class reg(models.Model):
    firstname=models.CharField(max_length=25)
    lastname=models.CharField(max_length=25)
    phonenumber=models.BigIntegerField( )
    dob=models.DateField()
    Email=models.EmailField(max_length=50)
    password=models.CharField(max_length=30)
    cpassword=models.CharField(max_length=30)

class FlightSchedule(models.Model):
    departure_airport = models.CharField(max_length=100)
    arrival_airport = models.CharField(max_length=100)
    departing_date = models.DateField()
    returning_date = models.DateField()

    def __str__(self):
        return self.departure_airport,self.arrival_airport,self.departing_date,self.returning_date
class confrimflight(models.Model):
    GENDER_CHOICES=[('Male','Male'),
                    ('Female','Female'),]
   
    name=models.CharField(max_length=50)
    gender=models.CharField(max_length=12,choices=GENDER_CHOICES)
    dob=models.DateField()
    national=models.CharField()
    Email=models.EmailField()
    phone=models.BigIntegerField(unique=True)

    def __str__(self):
        return self.name,self.Email,self.phone

class travel(models.Model):
    TRIP_CHOICS=[('One-Way','One-Way'),('Round-Trip','Round-Trip'),('Multi-City','Multi-City'),]
    Time_prefered=[('Morning','Morning'),('Afternoon','Afternoon'),('Evening','Evening'),]
    trip_choice=models.CharField(max_length=17,choices=TRIP_CHOICS)
    depature=models.CharField(max_length=50)
    destination=models.CharField(max_length=50)
    time=models.CharField(max_length=20,choices=Time_prefered)
     
    def __str__(self):
        return self.trip_choice,self.depature,self.destination,self.time

