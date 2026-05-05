from django.contrib import admin
from .models import Department
from .models import Doctor
from .models import Booking
from .models import ContactInfo

# Register your models here.
admin.site.register(Department)
admin.site.register(Doctor)  
admin.site.register(Booking)  
admin.site.register(ContactInfo)
