
import django_filters
from .models import Hotel,Room


class HotelFilter(django_filters.FilterSet):
    class Meta:
        model = Hotel
        fields = {
            'city': ['exact'],
            'country': ['exact'],
            'service': ['exact'],
        }


class RoomFilter(django_filters.FilterSet):
     class Meta:
        model = Room
        fields = {
            'room_type': ['exact'],
            'price': ['gt', 'lt'],
            }