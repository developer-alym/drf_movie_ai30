from django.urls import path, include
from .views import (UserProfileViewSet, CountryViewSet, GenreViewSet,
                    DirectorViewSet, ActorViewSet, MovieListViewSet, MovieDetailViewSet, MovieMomentsViewSet,
                    MovieLanguageViewSet, FavoriteViewSet, ReviewViewSet, CustomLoginView, RegisterView, LogoutView)
from rest_framework import routers


router = routers.DefaultRouter()

router.register(r'user_profile', UserProfileViewSet, basename='user-profile')
router.register(r'country', CountryViewSet, basename='country')
router.register(r'genre', GenreViewSet, basename='genre')
router.register(r'director', DirectorViewSet, basename='director')
router.register(r'actor', ActorViewSet, basename='actor')
router.register(r'movie_moments', MovieMomentsViewSet, basename='movie-moments')
router.register(r'movie_language', MovieLanguageViewSet, basename='movie_language')
router.register(r'favorite', FavoriteViewSet, basename='favorite')
router.register(r'review', ReviewViewSet, basename='review')


urlpatterns = [
    path('', include(router.urls)),

    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),

    path('movie/', MovieListViewSet.as_view(), name='movie-list'),
    path('movie/<int:pk>/', MovieDetailViewSet.as_view(), name='movie-detail'),

]

