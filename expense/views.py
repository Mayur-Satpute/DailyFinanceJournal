from django.shortcuts import render,redirect
from .forms import ExpenseForm
from .models import *
from account.views import get_balance

# Create your views here.
def addexpense(request):
    if request.method == "POST":
        expense = request.POST.get('expense')
        expense_type = request.POST.get('expense_type')
        expense_month = request.POST.get('expense_month')
        description = request.POST.get('description')

        if get_balance(request) > int(expense):
            exp = Expense()
            exp.expense = expense
            exp.expense_type = expense_type
            exp.expense_month = expense_month
            exp.description = description
            exp.user = request.user
            exp.save()                # <<< SAVE MANUALLY
            return redirect('/')
        else:
            f = ExpenseForm()
            content = {'expenses': f, 'msg': 'Insufficient Balance'}
            return render(request, 'addexpense.html', content)

    else:
        f = ExpenseForm()
        content = {'expenses': f}
        return render(request, 'addexpense.html', content)


    
def expenselist(request):
    uid = request.session.get('uid')

    expenses = Expense.objects.filter(user=uid)
    exts = set()

    for i in expenses:
        exts.add(i.expense_type)

    content = {'expenses': expenses, 'exts': exts}

    return render(request, 'expenselist.html', content)


def editexpense(request, id):
    exp = Expense.objects.get(id=id)

    if request.method == 'POST':
        exp.expense = request.POST.get('expense')
        exp.expense_type = request.POST.get('expense_type')
        exp.expense_month = request.POST.get('expense_month')
        exp.description = request.POST.get('description')
        exp.user = request.user

        exp.save()
        return redirect('expense:expenselist')
    
    else:
        return render(request, 'editexpense.html', {
            'exp': exp,
            'user': request.user.username
        })
    
def deleteexpense(request,id):
    f=Expense.objects.get(id=id)
    f.delete()
    return redirect('expense:expenselist')

def search(request):
    uid = request.session.get('uid')
    query = request.POST.get('search')

    expenses = Expense.objects.filter(user=uid, expense_type__icontains=query)

    # sidebar types (must send every time)
    extype = set(Expense.objects.filter(user=uid).values_list('expense_type', flat=True))

    return render(request, 'expenselist.html', {'expenses': expenses, 'extype': extype})



def sort_by_expensetype(request, ex):
    uid = request.session.get('uid')

    exp = Expense.objects.filter(user=uid)
    ext = set()

    for i in exp:
        ext.add(i.expense_type)

    exp = Expense.objects.filter(user=uid, expense_type=ex)

    con = {'expenses': exp, 'exts': ext}

    return render(request, 'expenselist.html', con)
