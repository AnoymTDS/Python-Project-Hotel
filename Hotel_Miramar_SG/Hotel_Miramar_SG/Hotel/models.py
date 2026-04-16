from django.db import models
from Customers.models import Customer
import uuid
from django.core.validators import MinValueValidator
from datetime import date, timedelta


# from .utils import presidential_room_ids
# Create your models here.


# Manage Room Booking Details
# Approve/disapprove Booked Room
# Manage Front end Slider
# Update Profile


# 25 for each of the types of rooms and 15 for each of the suites 


class SliderImage(models.Model):
    title = models.CharField(max_length=100, blank=True)
    image = models.ImageField(upload_to='slider_images/')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


class Room(models.Model):
    free_wifi = models.BooleanField(default=True)
    electric_kettle = models.BooleanField(default=True)
    room_safe = models.BooleanField(default=True)
    hair_dryer = models.BooleanField(default=True)
    tv_with_mirror_casting = models.BooleanField(default=True)
    rain_shower = models.BooleanField(default=True)
    work_desk = models.BooleanField(default=True)
    is_booked = models.BooleanField(default=False)
    bath_robe_slippers = models.BooleanField(default=True)

    # date and time of reservation of the room, extension of the reservation,change of booked room


class Standard_room(Room):
    bed_type = models.CharField(max_length=255, default="2 twin or 1 king")
    breakfast = models.BooleanField(default=False)
    room_information = models.TextField(
        default="With our Standard Room, you will have everything you need for a comfortable stay and a good night’s sleep. Enjoy the large bed, in-room coffee and tea facilities, and free Wi-Fi. Other services include a magnifying mirror and a hairdryer. Choose between double or twin beds.")
    max_occupancy = models.CharField(
        max_length=255, default="2 adults and 1 child(0-11)")
    lounge_access = models.BooleanField(default=False)
    size_of_room = models.CharField(max_length=255, default="29m²")
    price = models.DecimalField(max_digits=6, decimal_places=2, default=120)
    room_number = models.CharField(max_length=10, unique=True, default=1)
    
    def __str__(self) -> str:
        return f"STANDARD ROOM {self.room_number}"
    
    
    def room_count(self):
        Standard_room.objects.filter(Standard_room = self).count()
        


class Family_room(Room):
    bed_type = models.CharField(max_length=255, default="2 king")
    breakfast = models.BooleanField(default=False)
    room_information = models.TextField(
        default="When traveling with friends or family, book multiple rooms together for optimal space and convenience. Enjoy your privacy while being conveniently close to the rest of your group, along with all the amenities of our Standard Rooms.")
    max_occupancy = models.CharField(
        max_length=255, default="2 adults and 1-3 children(0-11)")
    lounge_access = models.BooleanField(default=False)
    size_of_room = models.CharField(max_length=255, default="32m²")



class Premium_room(Room):
    bed_type = models.CharField(max_length=255, default="2 twin or 1 king")
    breakfast = models.BooleanField(default=False)
    room_information = models.TextField(
        default="Our Premium Rooms are ideal if you enjoy spacious surroundings. They include the same amenities as the Superior Rooms, while also offering more space for extra comfort.")
    max_occupancy = models.CharField(
        max_length=255, default="2 adults")
    lounge_access = models.BooleanField(default=True)
    size_of_room = models.CharField(max_length=255, default="42m²")
    lagoon_view = models.BooleanField(default=True)
    city_view = models.BooleanField(default=False)

class Standard_suite(Room):
    bed_type = models.CharField(max_length=255, default="1 or 2 king")
    breakfast = models.BooleanField(default=False)
    room_information = models.TextField(
        default="Our Executive Room allows guests to relax in a large lounge area with natural light, enjoy an extensive selection of drinks from the minibar, and browse a range of daily newspapers and magazines. Free Wi-Fi, a coffee machine, and delicious snacks ensure a comfortable stay.")
    max_occupancy = models.CharField(
        max_length=255, default="2 adults 1 child(0-11)")
    lounge_access = models.BooleanField(default=True)
    size_of_room = models.CharField(max_length=255, default="42m²")
    lagoon_view = models.BooleanField(default=True)
    living_room = models.BooleanField(default=True)
    

class Executive_suite(Room):
    bed_type = models.CharField(max_length=255, default="1 or 2 king")
    breakfast = models.BooleanField(default=True)
    room_information = models.TextField(
        default="Our Executive Room allows guests to relax in a large lounge area with natural light, enjoy an extensive selection of drinks from the minibar, and browse a range of daily newspapers and magazines. Free Wi-Fi, a coffee machine, and delicious snacks ensure a comfortable stay.")
    max_occupancy = models.CharField(
        max_length=255, default="2 adults 1-2 children(0-11)")
    lounge_access = models.BooleanField(default=True)
    size_of_room = models.CharField(max_length=255, default="42m²")
    lagoon_view = models.BooleanField(default=True)
    Balcony = models.BooleanField(default=True)
    living_room = models.BooleanField(default=True)


class Presidential_suite(Room):
    bed_type = models.CharField(max_length=255, default="2 king")
    breakfast = models.BooleanField(default=True)
    room_information = models.TextField(
        default="The expansive Presidential Suite boasts a separate living area and two bedrooms, ideal for families and friends. Enjoy a hot drink from the coffee machine, while unwinding in your bathrobe and slippers after a day of sightseeing. Link your phone or laptop to the TV to watch films from your personal collection.")
    max_occupancy = models.CharField(
        max_length=255, default="2 adults 1-3 children(0-11)")
    lounge_access = models.BooleanField(default=True)
    size_of_room = models.CharField(max_length=255, default="100m²")
    lagoon_view = models.BooleanField(default=True)
    living_room = models.BooleanField(default=True)
    # presidential_room_ids()# = models.CharField(max_length=255, default="True")
    


# class Booking():
#     total_price = models.IntegerField(default="$100")
#     Customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True,  blank=True)
#     Standard_room  = models.ForeignKey(Standard_room, on_delete=models.SET_NULL, null=True, blank=True)
#     Standard_room = models.ManyToManyField(Standard_room)
#     check_in_date = models.DateField
#     check_out_date = models.DateField
#     total_days = models.IntegerField(default=0)
#     checked_in = models.BooleanField(default=False)
#     checked_out = models.BooleanField(default=False)
    
    
#     checked_in_tracker = models.BooleanField(default=False)
#     checked_out_tracker = models.BooleanField(default=False)
#     date = models.DateTimeField(auto_now_add=True)
    
class Booking(models.Model):
    room = models.ForeignKey(Standard_room, on_delete=models.CASCADE)  # Foreign key to Standard_room
    Customer = models.ForeignKey(Customer, on_delete=models.CASCADE)  # User who made the booking
    check_in_date = models.DateField()
    check_out_date = models.DateField( validators=[MinValueValidator(limit_value=date.today() + timedelta(days=1))])
    special_requests = models.TextField(blank=True)  # Optional special requests
    booking_date = models.DateTimeField(auto_now_add=True)  # Date and time of booking creation
    total_days = models.IntegerField(default=0)
    is_confirmed = models.BooleanField(default=False)  # Whether the booking is confirmed
    booking_id = models.CharField(max_length=10, unique=True, default=uuid.uuid4().hex[:10])
    

    def __str__(self):
        return f"Booking #{self.booking_id} - {self.room.room_information} - {self.check_in_date} to {self.check_out_date}"

    def is_available(self):
        # Check if the room is available for the requested dates
        existing_bookings = Booking.objects.filter(
            room=self.room,
            check_in_date__lte=self.check_out_date,
            check_out_date__gte=self.check_in_date,
        ).exclude(pk=self.pk)  # Exclude current booking if editing
        return not existing_bookings.exists()

    def calculate_total_price(self):
        # Calculate total price based on room price and number of nights
        num_nights = (self.check_out_date - self.check_in_date).days + 1
        return self.room.price * num_nights
    def __str__(self):
        return f"{self.booking_id} "
    
    def rooms(self):
        return self.Standard_room.all().count()
        # return self.Family_room.all().count()
        # return self.Standard_room.all().count()
        # return self.Standard_room.all().count()
        # return self.Standard_room.all().count()
        # return self.Standard_room.all().count()
    
# availability of room





