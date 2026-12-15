from django.contrib import admin
from .models import Bus, Booking

admin.site.site_header = "WARENG Admin"
admin.site.site_title = "WARENG Admin Portal"
admin.site.index_title = "Welcome to WARENG - Manage Vehicles & Bookings"

@admin.register(Bus)
class BusAdmin(admin.ModelAdmin):
    list_display = ('bus_name', 'source', 'destination', 'departure_time', 'price', 'available_seats', 'total_seats')
    search_fields = ('bus_name', 'source', 'destination')
    list_filter = ('source', 'destination')

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        'passenger_name',
        'passenger_phone',
        'get_car',
        'get_route',
        'boarding_point',
        'dropoff_point',
        'get_departure',
        'seat_numbers',
        'total_amount',
        'payment_status',
        'mpesa_receipt',
    )
    list_filter = ('payment_status', 'bus', 'booking_date')
    search_fields = ('passenger_name', 'passenger_phone', 'id_number', 'mpesa_code')
    ordering = ('-booking_date',)

    def get_car(self, obj):
        if obj.bus:
            # If you have plate_number it will show, if not, it just shows bus_name
            plate = getattr(obj.bus, 'plate_number', '') or getattr(obj.bus, 'number_plate', '')
            return f"{obj.bus.bus_name} {plate}".strip()
        return "-"
    get_car.short_description = "CAR"

    def get_route(self, obj):
        if obj.bus:
            return f"{obj.bus.source} → {obj.bus.destination}"
        return "-"
    get_route.short_description = "ROUTE"

    def get_departure(self, obj):
        if obj.bus and obj.bus.departure_time:
            return obj.bus.departure_time.strftime("%d %b %I:%M %p")
        return "-"
    get_departure.short_description = "DEPARTURE"