from django.shortcuts import render, redirect
from core.forms import RegisterForm
from core.models import User

def index(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('core:success')
    form = RegisterForm()
    context = {'form': form}
    return render(request, 'index.html', context)

def users(request):
    users = User.objects.order_by('-id')
    return render(request, 'list.html', {'users': users})

def detail(request, id):
    user = User.objects.get(id=id)
    context = {'user': user}
    return render(request, 'detail.html',context)

def success(request):
    return render(request, 'success.html')

def approve(request,id):
    user = User.objects.get(id=id)
    user.status = 'Approved'
    user.save()
    return redirect('core:users')

def decline(request,id):
    user = User.objects.get(id=id)
    user.status = 'Declined'
    user.save()
    return redirect('core:users')

def make_admin(request,id):
    user = User.objects.get(id=id)
    user.role = 'Admin'
    user.save()
    return redirect('core:detail', id=id)

def make_user(request,id):
    user = User.objects.get(id=id)
    user.role = 'User'
    user.save()
    return redirect('core:detail', id=id)