from django.urls import path
from . import views as v

urlpatterns = [
    path('addincome',v.addincome,name='addincome'),
    path('incomelist',v.incomelist,name='incomelist'),
    path('editincome/<int:id>',v.editincome,name='editincome'),
    path('deleteincome/<int:id>',v.deleteincome,name='deleteincome'),
    path('search', v.search, name='search'),

]