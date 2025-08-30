from django.urls import path
from miniapp import views
urlpatterns = [
      path('home', views.home, name='home'),
      path('pyspider',views.pyspider, name='pyspider'),
      path('pystar',views.pystar, name='pystar'),
      path('qspider',views.qspider, name='qspider'),
      path('qstar',views.qstar, name='qstar'),
      
]
