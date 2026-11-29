from django.urls import include, path
from django.contrib import admin
from polls import views as polls_views

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    
    path('polls/', include('polls.urls')),
    path('admin/', admin.site.urls),
    path('health/', polls_views.health),
]
