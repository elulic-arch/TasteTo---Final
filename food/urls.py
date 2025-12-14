from django.urls import path
from .views import (
    home,
    about,
    signup_view,
    PlaceListView,
    PlaceCreateView,
    PlaceDetailView,
    PlaceUpdateView,
    PlaceDeleteView,
)

urlpatterns = [

    path("", home, name="home"),
    path("about/", about, name="about"),
    path("signup/", signup_view, name="signup"),

    path("explore/", PlaceListView.as_view(), name="place_list"),
    path("place/create/", PlaceCreateView.as_view(), name="place_create"),
    path("place/<int:pk>/", PlaceDetailView.as_view(), name="place_detail"),
    path("place/<int:pk>/update/", PlaceUpdateView.as_view(), name="place_update"),
    path("place/<int:pk>/delete/", PlaceDeleteView.as_view(), name="place_delete"),
]
