from django import forms
from FPtestapp.models import FilterModel
class FilterForms(forms.ModelForm):
    class Meta:
        model = FilterModel
        fields = '__all__'