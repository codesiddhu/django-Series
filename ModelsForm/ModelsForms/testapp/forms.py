from django import forms
from testapp.models import EmpModels

class EmpForm(forms.ModelForm):
    name =forms.CharField()
    dob = forms.DateField()
    email = forms.EmailField()
    address = forms.CharField(widget=forms.Textarea)

    class Meta:
        form = EmpModels
        fields = "__all__"
