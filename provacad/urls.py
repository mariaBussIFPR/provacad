from django.contrib import admin
from django.urls import path
from usuarios import views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.login_usuario, name='home'),
    path('login/', views.login_usuario, name='login'),
    path('registrar/', views.registrar_usuario, name='registrar'),
    path('bemvindo/', views.bemvindo, name='bemvindo'),
    
]
