from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from .forms import ServiceForm
from .models import Service
from django.contrib import messages

class clienthomeView(View):
    def get(self, request):
        return render(request, "clienthome.html")


class addservicesview(View):
    def get(self, request):
        form = ServiceForm()
        return render(request, "addservices.html", {"form": form})

    def post(self, request):
        form = ServiceForm(request.POST, request.FILES)
        if form.is_valid():
            service = form.save(commit=False)
            service.provider = request.user
            service.save()
            messages.success(request, "Service added successfully!")
            return redirect('myservices')
        return render(request, "addservices.html", {"form": form})


class MyServicesView(View):
    def get(self, request):
        services = Service.objects.filter(provider=request.user)
        return render(request, "myServices.html", {"services": services})


class DeleteMyServicesView(View):
    def get(self, request, *args, **kwargs):
        sid = kwargs.get('id')  # ✅ correct way
        service = get_object_or_404(Service, id=sid, provider=request.user)
        service.delete()
        messages.success(request, "Service deleted successfully!")
        return redirect('myservices')


class EditMyServicesView(View):
    def get(self, request, id):
        service = Service.objects.get(id=id)  # object.get, as you wanted
        form = ServiceForm(instance=service)
        return render(request, "editservices.html", {"form": form})

    def post(self, request, id):
        service = Service.objects.get(id=id)
        form = ServiceForm(request.POST, request.FILES, instance=service)
        if form.is_valid():
            form.save()
            messages.success(request, "Service updated successfully!")
            return redirect('myservices')
        return render(request, "editservices.html", {"form": form})
