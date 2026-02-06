from django.urls import path
from .views import home_page_view, phone_detail

urlpatterns = [
    path('', home_page_view, name='home'),
    path('phone/<int:id>/', phone_detail, name='phone_detail'),
]