from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

from django.conf import settings    
from django.conf.urls.static import static 


urlpatterns = [
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('home/', views.home, name='home'),
    path('all-jewellery/', views.Alljewellery, name='all-jewellery'),   
    # path('bangles/', views.Bangles, name='bangles'),  # spelling check
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)





















# from django.urls import path
# from django.contrib.auth import views as auth_views
# from . import views
# from django.conf import settings    
# from django.conf.urls.static import static 
# from django.conf.urls.static import static


# urlpatterns = [
#     path('login/', auth_views.LoginView.as_view(), name='login'),
#     # path('logout/', auth_views.LogoutView.as_view(), name='logout'),
#     path('dashboard/', views.dashboard,name='dashboard'),
#     path('home/',views.home,name='home'),
#     path('all-jewellery/',views.Alljewellery,name='all-jewellery'),   
#     path('bangles/',views.Bangeles,name='bangles'),
# ]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


