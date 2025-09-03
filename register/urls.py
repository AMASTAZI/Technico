from django.conf import settings
from django.urls import path
from .import views
from django.conf.urls.static import static

urlpatterns = [
   
    path('',views.register, name='register'),
    path('inscription_request/', views.inscription_request, name='inscription_request'),
    path('inscription/technicien/', views.inscription_technicien, name='inscription/technicien'),
    path('signup/',views.signup, name='signup'),
    path('login_request/', views.login_request, name='login_request'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_request, name='logout'),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
