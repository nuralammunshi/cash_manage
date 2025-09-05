
from django.contrib import admin
from django.urls import path
from app.views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',loginPage,name='loginPage'),
    path('signuppage',signuppage,name='signuppage'),
    path('logoutpage',logoutpage,name='logoutpage'),
    path('changepassword',change_password,name='change_password'),
    path('homepage',dashboard,name='homepage'),
    path('profile',profile,name='profile'),
    path('updateprofile',updateprofile,name='updateprofile'),
    path('addexpance',addexpence,name='addexpence'),
    path('editexpance/<int:id>',editexpence,name='editexpence'),
    path('deleteexpance<int:id>',deleteexpence,name='deleteexpence'),
    path('addcash',addcash,name='addcash'),
    path('editcash/<int:id>',editcash,name='editcash'),
    path('deletecash/<int:id>',deletecash,name='deletecash'),
    path('transaction_list',transaction,name='transaction')
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
