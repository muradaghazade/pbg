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

def detail(request):
    return render(request, 'detail.html')

def success(request):
    return render(request, 'success.html')