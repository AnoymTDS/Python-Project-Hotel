from django.shortcuts import render, redirect
from django.http import JsonResponse, HttpResponseRedirect
from datetime import datetime 
from .models import Room, Standard_room, Booking, Family_room, Premium_room
from django.contrib.auth.decorators import login_required

# Create your views here.




def rooms(request):
  return render(request, 'rooms.html')


# @login_required
# def standard_rooms(request):
#   room = Room.objects.all()[0]
#   free_wifi = room.free_wifi
#   electric_kettle = room.electric_kettle
#   room_safe = room.room_safe
#   hair_dryer = room.hair_dryer
#   tv = room.tv_with_mirror_casting
#   rain_shower = room.rain_shower
#   work_desk = room.work_desk
#   bath_robe_slippers = room.bath_robe_slippers 
    
    
#   standard_room = Standard_room.objects.all()[0]
#   bed = standard_room.bed_type
#   max_occupancy = standard_room.max_occupancy
#   size_of_room = standard_room.size_of_room
#   room_info = standard_room.room_information
#   room_number = standard_room.room_number
  
#   context = {
#         'room_number':room_number,
#         'max_occupancy': max_occupancy,
#         'bed' : bed,
#         'size_of_room' : size_of_room,
#         'room_information' : room_info,
        
#         'free_wifi' : free_wifi,
#         'electric_kettle' : electric_kettle,
#         'room_safe' : room_safe,
#         'hair_dryer' : hair_dryer,
#         'tv' : tv,
#         'rain_shower' : rain_shower,
#         'hair_dryer' : hair_dryer,
#         'work_desk' : work_desk,
#         'bath_robe_slippers' : bath_robe_slippers,
           
        
#     }
    
  
#   return render(request, 'Standard-Room.html', context)


def add_to_selection(request):
  room_selection = {
    
  }
  room_selection[str(request.GET['id'])] = {
    'hotel_id' : request.GET['hotel_id'],
    'room_name' : request.GET['room_name'],
    'room_price' : request.GET['rom_price'],
    'room_number' : request.GET['room_number'],
    'room_type' : request.GET['room_type'],
    'checkin' : request.GET['checkin'],
    'adult' : request.GET['adult'],
    'children' : request.GET['children'],

  }
  if 'selection_data_obj' in request.session:
    if str(request.get['id']) in request.session['selection_data_obj']:
      selection_data = request.session['selection_data_obj']
      selection_data[str(request.get['id'])]['adult'] = int(room_selection[str(request.GET['id'])]['adult'])
      request.session['selection_data_obj'] = selection_data
    else:
      selection_data = request.session['selection_data_obj']
      selection_data.update(room_selection)
      request.session['selection_data_obj'] = selection_data
  else:
    request.session['selection_data_obj'] = room_selection
    
    
    data = {
      "data" : request.session['selection_data_obj'],
      "total_selected_items" : request.session['selection_data_obk']
    }
    
    return JsonResponse(data)
  
  


def create_booking(request):
    if request.method == 'POST':
        # Access data from individual form fields
        room_id = request.POST['room']  # Assuming room selection is made elsewhere (e.g., URL parameter)
        selected_room = Standard_room.objects.get(pk=room_id)  # Retrieve room object

        check_in_date = datetime.strptime(request.POST['checkin'], '%Y-%m-%d').date()  # Convert string to date object
        check_out_date = datetime.strptime(request.POST['checkout'], '%Y-%m-%d').date()

        num_guests = int(request.POST['guests'])
        special_requests = request.POST.get('special_requests', '')  # Optional special requests field

        # Check room availability before creating booking
        if not selected_room.is_available(check_in_date, check_out_date):
            # Handle room unavailability (e.g., display error message)
            return render(request, 'booking_form.html', {'error_message': 'Room unavailable for selected dates'})

        # Create booking object with data
        booking = Booking.objects.create(
            room=selected_room,
            user=request.user,  # Assuming user is authenticated
            check_in_date=check_in_date,
            check_out_date=check_out_date,
            num_guests=num_guests,
            special_requests=special_requests,
        )

        # Calculate total price (optional)
        booking.total_days = (check_out_date - check_in_date).days + 1
        booking.save()  # Save total_days and any other calculated fields

        # Handle successful booking creation (e.g., redirect to confirmation page)
        return redirect('booking_confirmation', booking_id=booking.booking_id)
    else:
        available_rooms = Standard_room.objects.filter(is_available=True).select_related('room_type')
       
        return render(request, 'booking_form.html')
    





@login_required
def standard_rooms(request):
    if request.method == "POST":
        print(request.POST)
        # Access data from individual form fields
        room_id = request.POST['roomtype']  # Assuming room selection is made elsewhere (e.g., URL parameter)
        selected_room = Standard_room.objects.get(pk=room_id)  # Retrieve room object

        check_in_date = datetime.strptime(request.POST['checkin'], '%Y-%m-%d').date()  # Convert string to date object
        check_out_date = datetime.strptime(request.POST['checkout'], '%Y-%m-%d').date()

        num_guests = int(request.POST['guests'])
        special_requests = request.POST.get('special_requests', '')  # Optional special requests field

        # Check room availability before creating booking
        if not selected_room.is_available(check_in_date, check_out_date):
            # Handle room unavailability (e.g., display error message)
            return render(request, 'booking_form.html', {'error_message': 'Room unavailable for selected dates'})

        # Create booking object with data
        booking = Booking.objects.create(
            room=selected_room,
            user=request.user,  # Assuming user is authenticated
            check_in_date=check_in_date,
            check_out_date=check_out_date,
            num_guests=num_guests,
            special_requests=special_requests,
        )

        # Calculate total price (optional)
        booking.total_days = (check_out_date - check_in_date).days + 1
        booking.save()  # Save total_days and any other calculated fields

        # Handle successful booking creation (e.g., redirect to confirmation page)
        return redirect('booking_confirmation', booking_id=booking.booking_id)
    
    else:
        room = Room.objects.all()[0]
        free_wifi = room.free_wifi
        electric_kettle = room.electric_kettle
        room_safe = room.room_safe
        hair_dryer = room.hair_dryer
        tv = room.tv_with_mirror_casting
        rain_shower = room.rain_shower
        work_desk = room.work_desk
        bath_robe_slippers = room.bath_robe_slippers 
          
          
        standard_room = Standard_room.objects.all()[0]
        bed = standard_room.bed_type
        max_occupancy = standard_room.max_occupancy
        size_of_room = standard_room.size_of_room
        room_info = standard_room.room_information
        room_number = standard_room.room_number
        
        context = {
              'room_number':room_number,
              'max_occupancy': max_occupancy,
              'bed' : bed,
              'size_of_room' : size_of_room,
              'room_information' : room_info,
              
              'free_wifi' : free_wifi,
              'electric_kettle' : electric_kettle,
              'room_safe' : room_safe,
              'hair_dryer' : hair_dryer,
              'tv' : tv,
              'rain_shower' : rain_shower,
              'hair_dryer' : hair_dryer,
              'work_desk' : work_desk,
              'bath_robe_slippers' : bath_robe_slippers,
                
              
          }
        
        return render(request, 'Standard-Room.html', context)
    









# else:
#         available_rooms = Standard_room.objects.filter(is_available=True).select_related('room_type')
#         return render(request, 'booking_form.html')