from django.contrib import admin
from django.urls import path, include
from django.conf.urls import handler404, handler500

urlpatterns = [
    path('admin/', admin.site.urls),
    path('students/', include('students.urls')),
    path('', include('students.urls')),  # Also include at root
]
admin.site.site_url = '/admin/'

handler404 = 'students.views.custom_404'
handler500 = 'students.views.custom_500'