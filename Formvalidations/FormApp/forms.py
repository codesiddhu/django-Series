from django import forms


class StudentForm(forms.Form):
    name =forms.CharField()
    feedback =forms.CharField(widget=forms.Textarea)
    def clean(self):
        print('Total Form Validation.....')
        total_cleaned_data = super().clean()
        print('Validating Name')