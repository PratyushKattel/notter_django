from django.shortcuts import render,redirect
from .models import Note
from .forms import Noteform
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.forms import UserCreationForm

def register_view(request):
    form=UserCreationForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('login')
    return render(request,'register.html',{'form':form})
# Create your views here.

def login_view(request):
    if request.method=="POST":
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(request,username=username,password=password)
        if user:
            login(request,user)
            return redirect('dashboard')
    return render(request,'login.html')

@login_required
def dashboard_view(request):
    notes=Note.objects.filter(user=request.user)
    return render(request,'dashboard.html',{'notes':notes})