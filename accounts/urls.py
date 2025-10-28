from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="index" ), # type: ignore
    path('product/', views.product, name="product" ), # type: ignore
    path('customer/<str:pk>', views.customer, name="customer" ), 
    path('create_order/<str:pk>', views.create_order, name="create_order" ), 
    path('update_order/<str:pk>', views.update_order, name="update_order" ), 
    path('delete/<str:pk>', views.delete_order, name="delete_order" ),
    path('register/', views.registerPage, name="register" ), 
    path('login/', views.loginPage, name="login" ),
    path('logout/', views.logoutUser, name="logout" ),
    path('user/', views.userPage, name="user"),
    path('accounts/', views.accountSettings, name="accounts")
]