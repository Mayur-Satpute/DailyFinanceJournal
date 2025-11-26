from django.urls import path
from . import views as v

urlpatterns = [
    path('addexpense',v.addexpense,name='addexpense'),
    path('expenselist',v.expenselist,name='expenselist'),
    path('editexpense/<int:id>',v.editexpense,name='editexpense'),
    path('deleteexpense/<int:id>',v.deleteexpense,name='deleteexpense'),
    path('search', v.search, name='search'),
    path('sort/<str:ex>',v.sort_by_expensetype,name='sort'),
]