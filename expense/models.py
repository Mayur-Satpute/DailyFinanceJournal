from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Expense(models.Model):
    expense=models.IntegerField()
    expense_type=models.CharField(max_length=20)
    expense_month=models.CharField(max_length=20)
    description=models.TextField()
    user=models.ForeignKey(User,on_delete=models.CASCADE)

    class Meta:
        db_table='expense'