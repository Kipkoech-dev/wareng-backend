from django.db import models

class Bus(models.Model):
    bus_number = models.CharField(max_length=20, unique=True)
    bus_name = models.CharField(max_length=100)
    source = models.CharField(max_length=100) # from - eg Nairobi
    destination = models.CharField(max_length=100) # to - eg Mombasa
    total_seats = models.IntegerField(default=60)
    available_seats = models.IntegerField(default=60)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    departure_time = models.DateTimeField()
    arrival_time = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.bus_name} - {self.source} to {self.destination}"

class Booking(models.Model):
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE, related_name='bookings')
    passenger_name = models.CharField(max_length=100)
    passenger_phone = models.CharField(max_length=20)
    id_number = models.CharField(max_length=20, blank=True, null=True)
    boarding_point = models.CharField(max_length=100, blank=True, null=True)
    dropoff_point = models.CharField(max_length=100, blank=True, null=True)
    next_of_kin_name = models.CharField(max_length=50, blank=True, null=True)
    next_of_kin_phone = models.CharField(max_length=20, blank=True, null=True)
    seats_booked = models.IntegerField(default=1)
    seat_numbers = models.CharField(max_length=200, blank=True,default="")
    booking_date = models.DateTimeField(auto_now_add=True)
    booking_time = models.DateTimeField(auto_now_add=True)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_status = models.CharField(max_length=20, default='PENDING')
    mpesa_receipt = models.CharField(max_length=50, blank=True, null=True)
    checkout_request_id = models.CharField(max_length=100, blank=True, null=True)

def _str_(self):
    car = self.bus.bus_name if self.bus else "No Car"
    route = f"{self.bus.source} → {self.bus.destination}" if self.bus else ""
    return f"{self.passenger_name} - {self.passenger_phone} | {car} | {route} | Seat {self.seat_numbers}"


from django.db.models.signals import post_delete
from django.dispatch import receiver

@receiver(post_delete, sender=Booking)
def return_seat_on_delete(sender, instance, **kwargs):
    bus = instance.bus
    bus.available_seats = min(bus.total_seats, bus.available_seats + instance.seats_booked)
    bus.save()

