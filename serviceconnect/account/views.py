from django.shortcuts import render, redirect
from django.views import View
from .forms import UserRegForm, LoginForm
from django.contrib.auth import authenticate, login
from django.contrib import messages


class HomeView(View):
    def get(self, request):
        return render(request, "index.html")


class RegView(View):
    def get(self, request):
        form = UserRegForm()
        return render(request, "Reg.html", {"form": form})

    def post(self, request):
        form = UserRegForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Registration successful! Please log in.")
            return redirect("login")
        else:
            messages.error(request, "Please correct the errors below.")
        return render(request, "Reg.html", {"form": form})


class LoginView(View):
    def get(self, request):
        form = LoginForm()
        return render(request, "login.html", {"loginform": form})

    def post(self, request):
        form = LoginForm(request.POST)
        if form.is_valid():
            uname = form.cleaned_data.get("username")
            pswrd = form.cleaned_data.get("password")

            user = authenticate(username=uname, password=pswrd)
            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome, {uname}!")
                return redirect("chome")  # Redirect to your dashboard or home
            else:
                messages.error(request, "Invalid username or password.")
        else:
            messages.error(request, "Invalid form submission.")

        return render(request, "login.html", {"loginform": form})
