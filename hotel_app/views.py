
from rest_framework import viewsets, permissions, generics
from .models import (UserProfile,Country,City,Hotel,Service,ImageHotel,
                     ImageRoom,Room,Review,BookingHotel)
from .serializers import (UserProfileSerializer,CountryListSerializer,CountryDetailSerializer,CityListSerializer,CityDetailSerializer,
                          HotelListSerializer,HotelDetailSerializer,ServiceSerializer,ImageHotelSerializer,ImageRoomSerializer,
                          RoomSerializer,ReviewSerializer,BookingHotelSerializer)
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter,OrderingFilter
from .filters import HotelFilter,RoomFilter
from .pagination import HotelPagination,RoomPagination
from .permissions import CheckOwner, CheckRole

class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class CountryListViewSet(generics.ListCreateAPIView):
    queryset = Country.objects.all()
    serializer_class = CountryListSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class CountryDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Country.objects.all()
    serializer_class = CountryDetailSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class CityListViewSet(generics.ListCreateAPIView):
    queryset = City.objects.all()
    serializer_class = CityListSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class CityDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = City.objects.all()
    serializer_class = CityDetailSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class HotelListViewSet(generics.ListCreateAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelListSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, CheckRole]
    filter_backends = [DjangoFilterBackend, SearchFilter,OrderingFilter]
    filterset_class = HotelFilter
    search_fields = [
        'hotel_name',
        'city__city_name',
        'country__country_name',
        'service__service_name',
    ]
    pagination_class = HotelPagination

class HotelDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelDetailSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly,CheckOwner]



class ServiceViewSet(viewsets.ModelViewSet):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class ImageHotelViewSet(viewsets.ModelViewSet):
    queryset = ImageHotel.objects.all()
    serializer_class = ImageHotelSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class ImageRoomViewSet(viewsets.ModelViewSet):
    queryset = ImageRoom.objects.all()
    serializer_class = ImageRoomSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class RoomViewSet(viewsets.ModelViewSet):
    queryset = Room.objects.all()
    serializer_class = RoomSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter,OrderingFilter]
    filterset_class = RoomFilter
    search_fields = [
        'hotel__hotel_name',
        'hotel__city__city_name'
    ]
    ordering_fields = ['price']
    pagination_class = RoomPagination

class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class BookingHotelViewSet(viewsets.ModelViewSet):
    queryset = BookingHotel.objects.all()
    serializer_class = BookingHotelSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
