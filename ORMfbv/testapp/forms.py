from django import forms
from testapp.models import EmployeeModel

class EmpForm(forms.ModelForm):
    class Meta:
        model = EmployeeModel        # ✅ THIS IS REQUIRED
        fields = '__all__'