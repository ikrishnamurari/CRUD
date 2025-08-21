from django.urls import path
from . import views
urlpatterns = [
    path('home/',views.home),
    path('about/',views.about),
    path('contact/',views.contact),
    path('view-employees/',views.viewEmployees),
    path('new-employee-form/',views.newEmployeeForm),
    path('insert-employee/',views.insertEmployee),
    path('update-employee-form',views.updateEmployeeForm),
    path('update-employee/',views.updateEmployee),
    path('delete-employee',views.deleteEmployee),
    #User login and logout
    path('signup/',views.signup),
    path('save-user/',views.saveUser),
    path('login/',views.login),
    path('login-validate/',views.loginValidate),
    path('logout',views.logout)
   

]   