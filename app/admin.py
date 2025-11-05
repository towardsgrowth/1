from django.contrib import admin
from .models import Instructor,Course

admin.site.register([Course, Instructor])
