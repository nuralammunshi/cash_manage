from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUserModel(AbstractUser):
      full_name = models.CharField(max_length=255,null=True, blank=True)
      bio = models.TextField(blank=True,null=True)
      location = models.CharField(max_length=100, blank=True,null=True)
      gender = models.CharField(max_length=10, choices=(('male', 'Male'), ('female', 'Female')), blank=True,null=True)
      birth_date = models.DateField(blank=True, null=True)
      phone = models.CharField(max_length=15, blank=True, null=True)
      profile_picture = models.ImageField(upload_to='profile_pictures/', blank=True, null=True)



class AddCashModel(models.Model):
    user = models.ForeignKey(CustomUserModel, on_delete=models.CASCADE,related_name='add_cash')
    source = models.CharField(max_length=100, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    datetime = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.amount} at {self.datetime}"
    

class ExpenseModel(models.Model):
     user=models.ForeignKey(CustomUserModel,on_delete=models.CASCADE,related_name='expenses')
     description = models.TextField(blank=True, null=True)
     amount = models.DecimalField(max_digits=10, decimal_places=2)
     datetime = models.DateTimeField(auto_now_add=True)

     def __str__(self):
         return f"{self.user.username} - {self.amount} at {self.datetime}"
     


class DalytotalModel(models.Model):
    user = models.ForeignKey(CustomUserModel, on_delete=models.CASCADE, related_name='daily_totals')
    date = models.DateField()
    total_income = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_expense = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    current_balance=models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.user.username} - {self.date}"
