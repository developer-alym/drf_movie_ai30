from rest_framework import serializers
from .models import (UserProfile, Country, Genre, Director,
                     Actor, Movie, MovieLanguage, MovieMoments, Review, Favorite)
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username', 'email', 'password', 'first_name', 'last_name', 'age',
                  'phone_number', 'status']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class UserProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username']

class CountrySerializers(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = '__all__'

class GenreSerializers(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = '__all__'

class DirectorSerializers(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = '__all__'

class ActorSerializers(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = '__all__'

class MovieListSerializers(serializers.ModelSerializer):
    country = CountrySerializers(many=True)
    genre = GenreSerializers(many=True)
    get_avg_rating = serializers.SerializerMethodField()
    get_count_rating = serializers.SerializerMethodField()

    class Meta:
        model = Movie
        fields = ['id', 'status', 'movie_name', 'movie_image', 'get_avg_rating', 'get_count_rating',
                  'release_date', 'country', 'genre',]

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_rating(self, obj):
        return obj.get_count_rating()


class MoviMomentsSerializers(serializers.ModelSerializer):
    class Meta:
        model = MovieMoments
        fields = ['id', 'movie_moments']

class MovieLanguageSerializers(serializers.ModelSerializer):
    class Meta:
        model = MovieLanguage
        fields = ['id', 'language_name', 'movie_video']

class ReviewSerializers(serializers.ModelSerializer):
    user = UserProfileSerializers()
    
    class Meta:
        model = Review
        fields = ['id', 'user', 'comment', 'stars']

class FavoriteSerializers(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = '__all__'

class MovieDetailSerializers(serializers.ModelSerializer):
    country = CountrySerializers(many=True)
    director = DirectorSerializers(many=True)
    genre = GenreSerializers(many=True)
    actor = ActorSerializers(many=True)
    movie_language = MovieLanguageSerializers(read_only=True, many=True)
    moments = MoviMomentsSerializers(read_only=True, many=True)
    reviews = ReviewSerializers(read_only=True, many=True)
    get_avg_rating = serializers.SerializerMethodField()
    get_count_rating = serializers.SerializerMethodField()


    class Meta:
        model = Movie
        fields = ['id', 'status', 'movie_name', 'movie_image', 'movie_trailer', 'get_avg_rating', 'get_count_rating',
                  'release_date', 'country', 'director', 'genre',
                  'type_quality', 'time_movie', 'actor', 'description',
                  'movie_language', 'moments', 'reviews']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_rating(self, obj):
        return obj.get_count_rating()
