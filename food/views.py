from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView
)
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Place

def home(request):
    return render(request, "food/home.html")


def about(request):
    return render(request, "food/about.html")


class PlaceListView(ListView):
    model = Place
    template_name = "food/place_list.html"
    context_object_name = "places"


class PlaceDetailView(DetailView):
    model = Place
    template_name = "food/place_detail.html"


class PlaceCreateView(CreateView):
    model = Place
    fields = ["name", "description", "address", "website", "image"]
    template_name = "food/place_form.html"
    success_url = reverse_lazy("place_list")


class PlaceUpdateView(UpdateView):
    model = Place
    fields = ["name", "description", "address", "website", "image"]
    template_name = "food/place_form.html"
    success_url = reverse_lazy("place_list")


class PlaceDeleteView(DeleteView):
    model = Place
    template_name = "food/place_confirm_delete.html"
    success_url = reverse_lazy("place_list")


def signup_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = UserCreationForm()

    return render(request, "registration/signup.html", {"form": form})
