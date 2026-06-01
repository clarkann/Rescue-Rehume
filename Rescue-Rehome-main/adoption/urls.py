from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('adopt/', views.adopt, name='adopt'),
    path('donate/', views.donate, name='donate'),
    path('donation-form/', views.donation_form, name='donation_form'),
    path('adoption-form/', views.adoption_form, name='adoption_form'),
    path('pet/<int:pet_id>/', views.pet_detail, name='pet_detail'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('signup/', views.signup, name='signup'),
]
