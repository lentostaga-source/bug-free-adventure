from django.contrib import admin
from .models import Student
from django.contrib.auth.models import Group, User

# PROTECTION PARA HINDI MADELETE ANG STUDENTS
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    # ITO ANG MAGPAPAWALA NG DELETE BUTTON
    def has_delete_permission(self, request, obj=None):
        return False
    
    # Optional: Maganda ang display sa admin
    list_display = ['name', 'age', 'course', 'year_level']
    list_filter = ['course', 'year_level']
    search_fields = ['name']

# I-unregister ang Group at User models
admin.site.unregister(Group)
admin.site.unregister(User)