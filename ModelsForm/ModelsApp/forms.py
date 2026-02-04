from django import forms
from ModelsApp.models import ModelForm
class ModelsFormData(forms.Form):
    name =forms.CharField()
    marks = forms.IntegerField()
    address =forms.CharField(widget=forms.Textarea)

    class Meta:
        model =ModelForm
        fields = '__all__'

from django import forms
from ModelsApp.models import Student
class StudentForm(forms.ModelForm):
    name = forms.CharField()
    marks = forms.IntegerField()
    class Meta:
        model = Student
        fields = '__all__'