##<!--end user nunchi forms recieve chesukovali , ante user create chesi add cheyadam epudu only admin matram ey cheyaglthadu, okavela new user add avali ante aa user ki access undadhu , 
#so manam oka form create chesi aa form frontedn lo work avali evaraina kotha user login ayi vala credentials kani enter chesthe adhi direct ga database lo add aipothadi, yala aithe new user swiggy open chesi account create chesukuntado ala -->
from app.models import Employee
from django import forms
class EmployeeForm(forms.ModelForm):
    class Meta:  #user ichina input ni recieve chesukuntundi aa data ni models.py lo store chesukuntundi
        model=Employee
        fields='__all__'  #na data velli anni columns lo store avali



