from django.urls import path
from .views import *

urlpatterns = [
    path('',home,name="home"),
    path("bill-generator/", bill_generator, name="bill_generator"),
    path("expense-tracker/", expense_tracker, name="expense_tracker"),
    path("task_timer/", task_timer, name="task_timer"),
]
