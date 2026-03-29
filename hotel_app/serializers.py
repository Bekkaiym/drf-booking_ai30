from rest_framework import serializers
from .models import  (UserProfile,Country,City,Hotel,Service,ImageHotel,
                     ImageRoom,Room,Review,BookingHotel)

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('id','username')


class CountryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ('id','country_name','country_image')


class CityListSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ('id', 'city_name')


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ('id','service_name','service_image')

class HotelListSerializer(serializers.ModelSerializer):
    country = CountryListSerializer()
    city =  CityListSerializer()
    get_avg_rating = serializers.SerializerMethodField()
    get_count_review = serializers.SerializerMethodField()

    class Meta:
        model = Hotel
        fields = ('id','hotel_image','hotel_name','city','country','get_avg_rating','get_count_review',)

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_review(self, obj):
        return obj.get_count_review()



class HotelSimpleSerializer(serializers.ModelSerializer):
    service = ServiceSerializer(many=True)
    owner = UserProfileSerializer()

    class Meta:
        model = Hotel
        fields = '__all__'


class CityDetailSerializer(serializers.ModelSerializer):
     hotel_city = HotelSimpleSerializer(read_only=True,many=True)
     class Meta:
        model = City
        fields = ('id', 'city_name','city_image','hotel_city')

class CountryDetailSerializer(serializers.ModelSerializer):
    hotel_country = HotelSimpleSerializer(read_only=True,many=True)
    class Meta:
        model = Country
        fields = ('id','country_name','country_image','hotel_country')


class ImageHotelSerializer(serializers.ModelSerializer):
    class Meta:
      model = ImageHotel
      fields = '__all__'

class ImageRoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = ImageRoom
        fields = '__all__'

class RoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = '__all__'

class ReviewSerializer(serializers.ModelSerializer):
    user = UserProfileSerializer()
    class Meta:
        model = Review
        fields = ('id','user','comment','stars',)

class BookingHotelSerializer(serializers.ModelSerializer):
    class Meta:
        model = BookingHotel
        fields = '__all__'

class HotelDetailSerializer(serializers.ModelSerializer):
    country = CountryListSerializer()
    city =  CityListSerializer()
    service = ServiceSerializer(many=True)
    owner = UserProfileSerializer()
    images_hotel = ImageHotelSerializer(many=True,read_only=True)
    reviews = ReviewSerializer(many=True,read_only=True)
    get_avg_rating = serializers.SerializerMethodField()
    get_count_review = serializers.SerializerMethodField()

    class Meta:
        model = Hotel
        fields = ('id','hotel_image','hotel_name','city','country','description','service','owner','images_hotel','reviews','get_avg_rating','get_count_review')

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_review(self, obj):
        return obj.get_count_review()
