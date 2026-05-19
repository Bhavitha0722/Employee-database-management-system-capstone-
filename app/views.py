from django.shortcuts import redirect, render
from .models import Employee
from app.forms import EmployeeForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
# Create your views here.
@login_required
def home(request):
   employees= Employee.objects.all()
   return render(request,'app/home.html',{'employees':employees}) 

def detail(request,id): #perticular details of employee
    employee=Employee.objects.get(id=id)
    return render(request,'app/employee_detail.html',{'employee':employee})

def add_employee(request):
   if request.method=='POST': #to view data in database
      form=EmployeeForm(request.POST,request.FILES) #browser lo add enter chesthe adhi database lo store avadaniki post methond use chestham
      if form.is_valid():     
         form.save()
         return redirect('employee_success')
      else:
          print(form.errors)
   else:
      form=EmployeeForm()
   return render(request,'app/add_employee.html',{'form':form})

def success_view(request):
   return render(request,'app/success.html')
def register(request):
   if request.method=='POST':
      form=UserCreationForm(request.POST)
      if form.is_valid():
         form.save()
         return redirect('login')
      else:
         form=UserCreationForm()
   form=UserCreationForm()
   return render(request,'app/register.html',{'form':form})