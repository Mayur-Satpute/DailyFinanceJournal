from django.shortcuts import render,redirect
from .forms import *
from .models import *

# Create your views here.
def addincome(request):
    if request.method == 'POST':
        inc = Income(
            income = request.POST.get('income'),
            income_type = request.POST.get('income_type'),
            income_month = request.POST.get('income_month'),
            description = request.POST.get('description'),
            user = request.user
        )
        inc.save()
        return redirect('/')
    else:
        return render(request, 'addincome.html')

    
def incomelist(request):
    uid = request.session.get('uid')

    incomes = Income.objects.filter(user=uid)
    content={'incomes': incomes}

    return render(request, 'incomelist.html', content)



def deleteincome(request,id):
    inc=Income.objects.get(id=id)
    inc.delete()
    return redirect('income:incomelist')



def editincome(request, id):
    inc = Income.objects.get(id=id)

    if request.method == 'POST':
        inc.income = request.POST.get('income')
        inc.income_type = request.POST.get('income_type')
        inc.income_month = request.POST.get('income_month')
        inc.description = request.POST.get('description')
        inc.user = request.user

        inc.save()
        return redirect('income:incomelist')
    
    else:
        return render(request, 'editincome.html', {
            'inc': inc,
            'user': request.user.username
        })

def search(request):
    uid = request.session.get('uid')
    query = request.POST.get('search')

    incomes = Income.objects.filter(
        user=uid,
        income_type__icontains=query 
    )
    content = {'incomes': incomes}
    
    return render(request, 'incomelist.html', content)

