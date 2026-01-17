from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),  # Itt volt az elírás (.urls kell .admin helyett)
    path('', include('core.urls')),
]