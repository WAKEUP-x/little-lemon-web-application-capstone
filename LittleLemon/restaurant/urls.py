from django.urls import path
from .views import BookingListCreateAPIView

urlpatterns = [
    path('bookings/', BookingListCreateAPIView.as_view(), name='booking-list-create'),
]
