from django.shortcuts import render,redirect
from .models import *
from django.contrib.auth import login, authenticate,logout,update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .forms import *
from django.db.models import Sum



def signuppage(request):
  if request.method == "POST":
    username=request.POST.get("username")
    email=request.POST.get('email')
    password=request.POST.get('password')
    confirm_password=request.POST.get('confirm_password')

    if CustomUserModel.objects.filter(username=username).exists():
        messages.error(request, 'Username already exists')
        return render(request,'signup.html')

    if password != confirm_password:
        messages.error(request, 'Passwords do not match')
        return redirect('signuppage')

    user = CustomUserModel.objects.create_user(username=username, email=email, password=password)
    messages.success(request, 'Account created successfully')
    return redirect('loginPage')

  return render(request,'signup.html')

def loginPage(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('homepage')
        else:
            messages.error(request, 'Invalid username or password')
            return redirect('loginPage')

    return render(request, 'login.html')


def logoutpage(request):
    logout(request)
    return redirect('loginPage')

@login_required
def change_password(request):
    if request.method == "POST":
        old_password = request.POST.get('old_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')

        user = request.user

        if not user.check_password(old_password):
            messages.error(request, "Old password is incorrect.")
        elif new_password != confirm_password:
            messages.error(request, "New password and confirm password do not match.")
        else:
            user.set_password(new_password)
            user.save()
            update_session_auth_hash(request, user)
            messages.success(request, "Password changed successfully.")
            return redirect('homepage')
    return render(request, 'changepass.html')
@login_required
def updateprofile(request):
    if request.method == 'POST':
        form = UpdateProfileForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully')
            return redirect('profile')
    else:
        form = UpdateProfileForm(instance=request.user)
    return render(request, 'update_profile.html', {'form': form})
@login_required
def dashboard(request):
      today = timezone.now().date()
      month = today.month
      year = today.year

      total_income = AddCashModel.objects.filter(user=request.user).aggregate(total=Sum('amount'))['total'] or 0
      total_expense = ExpenseModel.objects.filter(user=request.user).aggregate(total=Sum('amount'))['total'] or 0

      monthly_income = AddCashModel.objects.filter(
        user=request.user,
        datetime__year=year,
        datetime__month=month
    ).aggregate(total=Sum('amount'))['total'] or 0

      monthly_expense = ExpenseModel.objects.filter(
        user=request.user,
        datetime__year=year,
        datetime__month=month
    ).aggregate(total=Sum('amount'))['total'] or 0
      daily_income = AddCashModel.objects.filter(user=request.user, datetime__date=today).aggregate(total=Sum('amount'))['total'] or 0
      daily_expense = ExpenseModel.objects.filter(user=request.user, datetime__date=today).aggregate(total=Sum('amount'))['total'] or 0
      balance = total_income - total_expense
      daily_balance=daily_income-daily_expense
      monthly_balance=monthly_income-monthly_expense

      total=DalytotalModel.objects.filter(user=request.user,date=today).first()
      if total:
        total.total_income = daily_income
        total.total_expense = daily_expense
        total.current_balance = daily_balance
        total.save()
      else:
          DalytotalModel.objects.create(
              user=request.user,
              date=today,
              total_income=daily_income,
              total_expense=daily_expense,
              current_balance=daily_balance,
          )
      daily_total=DalytotalModel.objects.filter(user=request.user)

      context = {
          'total_income': total_income,
          'total_expense': total_expense,
          'daily_income': daily_income,
          'daily_expense': daily_expense,
          'balance': balance,
          'daily_balance': daily_balance,
          'monthly_expense' : monthly_expense,
          'monthly_income': monthly_income,
          'monthly_balance' : monthly_balance,
          'daily_total':daily_total

      }

      return render(request, 'homepage.html', context)



@login_required
def profile(request):
    return render(request, 'profile.html')


def transaction(request):
    today = timezone.now().date()
    income = AddCashModel.objects.filter(user=request.user, datetime__date=today)
    expense = ExpenseModel.objects.filter(user=request.user, datetime__date=today)

    context={
          'expense_list':expense,
          'cash_list':income,
    }
    return render(request,'transaction.html',context)

def addexpence(request):
    if request.method == 'POST':
        form = AddExpenseForm(request.POST)
        if form.is_valid():
            expense = form.save(commit=False)
            expense.user = request.user
            expense.save()
            messages.success(request, 'Expense added successfully')
            return redirect('transaction')
    else:
        form = AddExpenseForm()
    return render(request, 'addexpance.html', {'form': form})

def editexpence(request,id):
    expence=ExpenseModel.objects.get(id=id)
    if request.method == 'POST':
        form = AddExpenseForm(request.POST,instance=expence)
        if form.is_valid():
            expense = form.save(commit=False)
            expense.user = request.user
            expense.save()
            messages.success(request, 'Expense added successfully')
            return redirect('transaction')
    else:
        form = AddExpenseForm(instance=expence)
    return render(request, 'addexpance.html', {'form': form})
def deleteexpence(request,id):
    expence=ExpenseModel.objects.get(id=id).delete()
    return redirect('transaction')



def addcash(request):
    if request.method == 'POST':
        form=AddCashForm(request.POST)
        if form.is_valid():
            addcash=form.save(commit=False)
            addcash.user= request.user
            addcash.save()
            messages.success(request, 'Expense added successfully')
            return redirect('transaction')
    else:
        form=AddCashForm()
    return render(request,'addcash.html',{'form':form})


def editcash(request,id):
    cash=AddCashModel.objects.get(id=id)
    if request.method == 'POST':
        form=AddCashForm(request.POST,instance=cash)
        if form.is_valid():
            addcash=form.save(commit=False)
            addcash.user= request.user
            addcash.save()
            messages.success(request, 'Expense added successfully')
            return redirect('transaction')
    else:
        form=AddCashForm(instance=cash)
    return render(request,'addcash.html',{'form':form})
def deletecash (request,id):
    cash=AddCashModel.objects.get(id=id)
    cash.delete()
    return redirect('transaction')
    