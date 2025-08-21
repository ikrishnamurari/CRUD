from django.shortcuts import render,redirect
from django.http import HttpResponse,HttpResponseRedirect
# from testapp.models import Employee,User,Student
from .models import Employee,User

# Create your views here.

def authenticate(fun):
    def authentication(request):
        try:
            realname = request.session['realname']
        except KeyError:
            return redirect('/testapp/login/')
        return fun(request)
    return authentication 

@authenticate
def home(request):
   
    res = render(request,'home.html')
    return res

@authenticate
def about(request):
    return render(request,'about.html')

@authenticate
def contact(request):
    quote = "Water the root, enjoy the fruit"
    res = render(request,'contact.html',{'quote':quote})
    return res

@authenticate
def viewEmployees(request):
    employees = Employee.objects.all()
    try:
        msg = request.GET['msg']
    except:
        msg=""
    # employees = Employee.objects.filter(esalary__gt=25100).values()
    # print(employees[0])
    res = render(request,'view_employees.html',{'employees':employees,'msg':msg})
    return res

@authenticate
def newEmployeeForm(request):
    res = render(request,'new_employee.html')
    return res

@authenticate
def insertEmployee(request):
    e = Employee()
    e.eno = request.POST['eno']
    e.ename = request.POST['ename']
    e.esalary = request.POST['esalary']
    e.save()
    url1='http://127.0.0.1:8000/testapp/view-employees/'
    return HttpResponseRedirect(url1)

@authenticate
def updateEmployeeForm(request):
    id =  request.GET['id']
    emp = Employee.objects.filter(id__exact=id).values()
    res = render(request,'update_employee.html',{'emp':emp[0]})
    return res

@authenticate
def updateEmployee(request):
    id =  request.POST['id']
    emp = Employee.objects.filter(id__exact=id).values()
    e = Employee()
    e.id = request.POST['id']
    e.eno = request.POST['eno']
    e.ename = request.POST['ename']
    e.esalary = request.POST['esalary']
    e.save()
    url='http://127.0.0.1:8000/testapp/view-employees/'
    return HttpResponseRedirect(url)

@authenticate
def deleteEmployee(request):
    id = request.GET['id']
    e=Employee.objects.filter(id__exact = id)
    e.delete()
    url='http://127.0.0.1:8000/testapp/view-employees/?msg="Record Deleted"'
    return HttpResponseRedirect(url)

def signup(request):
    d1={}
    try:
        if request.GET['error']==str(1):
            d1['errormsg']='UserName already exists!'
    except:
        d1['errormsg']=''
    res = render(request,'signup.html',d1)
    return res

def saveUser(request):
    user = User()
    u=User.objects.filter(username = request.POST['username'])
    if not u:
        user.username = request.POST['username']
        user.password = request.POST['password']
        user.realname = request.POST['realname']
        user.save()
        url = 'http://127.0.0.1:8000/testapp/login'
    else:
        url = 'http://127.0.0.1:8000/testapp/signup?error=1'
    return HttpResponseRedirect(url) 

def login(request):
    d1={}
    try:
        if request.GET['error']==str(1):
            d1['errormsg']='Username or Password mismatch'
    except:
        d1['errormsg']=''
    res = render(request,'login.html',d1)
    return res

def loginValidate(request):
    try:
        user = User.objects.get(username = request.POST['username'],password = request.POST['password'])
        user.username
        request.session['username']=user.username
        request.session['realname']=user.realname
        url = 'http://127.0.0.1:8000/testapp/home/'
    except:
        url = 'http://127.0.0.1:8000/testapp/login?error=1'
    return HttpResponseRedirect(url) 

@authenticate
def logout(request):
      request.session.clear()
      return redirect('/testapp/login')

