from django.contrib import admin

from .models import  Standard_room, Family_room,Premium_room,Standard_suite,  Executive_suite,Presidential_suite, SliderImage, Booking
# Register your models here.


admin.site.register(Standard_room)
admin.site.register(Family_room)
admin.site.register(Premium_room)
admin.site.register(Standard_suite)
admin.site.register(Executive_suite)
admin.site.register(Presidential_suite)



class SliderImageAdmin(admin.ModelAdmin):
    list_display = ('title', 'order')
    list_editable = ('order',)
    ordering = ('order',)
    
admin.site.register(SliderImage, SliderImageAdmin)

class BookingAdmin(admin.ModelAdmin):
    list_display = ('customer','')
admin.site.register(Booking)