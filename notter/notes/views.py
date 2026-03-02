from django.shortcuts import render,redirect
from .models import Note
from .forms import Noteform
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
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

@login_required
def create_note_view(request):
    form=Noteform(request.POST or None)
    if form.is_valid():
        note=form.save(commit=False)
        note.user=request.user #the user is the one writing the note
        note.save()
        return redirect('dashboard')
    return render(request,'createnote.html',{'form':form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def update_note(request,pk):
    note=get_object_or_404(Note,id=pk,user=request.user)
    form =Noteform(request.POST or None,instance=note)
    if form.is_valid():
        form.save()
        return redirect('dashboard')
    return render(request,'createnote.html',{'form':form})

@login_required
def delete_note(request,pk):
    note=get_object_or_404(Note,id=pk,user=request.user)
    note.delete()
    return redirect('dashboard')