from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from .models import Party, Vote

def register(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('login')
    return render(request, 'register.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        user = authenticate(username=request.POST['username'], password=request.POST['password'])
        if user:
            login(request, user)
            return redirect('vote')
    return render(request, 'login.html')

@login_required
def vote(request):
    if Vote.objects.filter(user=request.user).exists():
        return redirect('result')
    parties = Party.objects.all()
    if request.method == 'POST':
        party = Party.objects.get(id=request.POST['party'])
        party.votes += 1
        party.save()
        Vote.objects.create(user=request.user, party=party)
        logout(request)
        return redirect('result')
    return render(request, 'vote.html', {'parties': parties})

@login_required
def result(request):
    return render(request, 'result.html', {'parties': Party.objects.all()})

def user_logout(request):
    # logout(request)
    return redirect('login')