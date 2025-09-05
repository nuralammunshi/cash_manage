from django import forms
from .models import *


class AddCashForm(forms.ModelForm):
      class Meta:
          model = AddCashModel
          fields = ['source', 'amount', 'description']
          widgets = {
               'source': forms.TextInput(attrs={'placeholder': 'e.g. Salary', "class": "form-control"}),
               'amount': forms.NumberInput(attrs={'placeholder': 'e.g. 1000', 'class': 'form-control'}),
               'description': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
          }

class AddExpenseForm(forms.ModelForm):
      class Meta:
          model = ExpenseModel
          fields = ['description', 'amount']
          widgets = {
               'amount': forms.NumberInput(attrs={'placeholder': 'e.g. 1000', 'class': 'form-control'}),
               'description': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
          }


class UpdateProfileForm(forms.ModelForm):
      class Meta:
           model = CustomUserModel
           fields = [  'first_name', 'last_name','email','phone','birth_date','gender','location','bio','profile_picture']
           widgets = {
               'email': forms.EmailInput(attrs={'class': 'form-control'}),
               'first_name': forms.TextInput(attrs={'class': 'form-control'}),
               'last_name': forms.TextInput(attrs={'class': 'form-control'}),
               'phone': forms.TextInput(attrs={'class': 'form-control'}),
               'birth_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
               'gender': forms.Select(attrs={'class': 'form-control'}),
               'location': forms.TextInput(attrs={'class': 'form-control'}),
               'bio': forms.Textarea(attrs={'class': 'form-control'}),
               'profile_picture': forms.ClearableFileInput(attrs={'class': 'form-control'}),
           }
