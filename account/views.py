from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from .models import LoginForm
from income.models import Income
from expense.models import Expense
from django.contrib.auth import authenticate,login,logout

# Create your views here.

def get_balance(request):
    uid=request.session.get('uid')
    inc=Income.objects.filter(user=uid)
    exp=Expense.objects.filter(user=uid)
    total_income=0
    total_expense=0
    for i in inc:
        total_income += i.income
    for i in exp:
        total_expense += i.expense
    
    balance=total_income - total_expense

    return balance


def home(request):
    content={'bal': get_balance(request)}
    return render(request, 'home.html', content)


def register(request):
    if request.method == 'POST':
        f = UserCreationForm(request.POST)
        f.save()
        return redirect('/')
    else:
        f = UserCreationForm()
        content={'form':f}
        return render(request,'register.html',content)
    

def Signin(request):
    if request.method == 'POST':
        uname = request.POST.get('username')
        pwd = request.POST.get('password')
        user = authenticate(username=uname,password=pwd)
        if user is not None:
            request.session['uid']=user.id
            login(request,user)
            return redirect('/')
        else:
            f = LoginForm()
            content={'form':f}
            return render(request,'signin.html',content)
    else:
        f = LoginForm()
        content={'form':f}
        return render(request,'signin.html',content)
    

def Signout(request):
    logout(request)
    return redirect('/')