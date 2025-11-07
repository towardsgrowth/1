from django.contrib import admin
from .models import Instructor, Course
from unfold.admin import ModelAdmin


@admin.register(Instructor)
class CustomAdminClass(ModelAdmin):
    list_display = ('full_name','email','phone','specialization')


@admin.register(Course)
class CustomAdminClass(ModelAdmin):
    list_display = ('title','description','price',)
# ------------------------------------------------------------------------------------------------------------
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User



@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Qo‘shimcha ma’lumotlar', {'fields': ('image', 'bio')}),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Qo‘shimcha ma’lumotlar', {'fields': ('image', 'bio')}),
    )


