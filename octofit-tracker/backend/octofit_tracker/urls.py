
from django.contrib import admin
from django.urls import path, include
from api.urls import api_root

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', api_root, name='api_root'),
    path('api/', include('api.urls')),
]
