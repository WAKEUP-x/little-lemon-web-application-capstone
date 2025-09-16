from rest_framework import generics
from .models import Booking
from .serializers import BookingSerializer

class BookingListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = BookingSerializer

    def get_queryset(self):
        date = self.request.GET.get('date')
        if date:
            return Booking.objects.filter(reservation_date=date)
        return Booking.objects.all()
