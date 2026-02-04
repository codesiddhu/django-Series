from django import forms

from django import forms

class StudentForms(forms.Form):
    name = forms.CharField()
    roll = forms.IntegerField()
    email = forms.EmailField()
    feedback = forms.CharField(widget=forms.Textarea)

    def clean(self):
        print('Total Form Validation.....')
        cleaned_data = super().clean()

        # Validate Name
        print('Validating Name')
        name = cleaned_data.get('name')
        if name and name[0].lower() != 's':
            raise forms.ValidationError('Name should start with "s"')

        # Validate Roll
        print('Validating Roll')
        roll = cleaned_data.get('roll')
        if roll is not None and roll <= 0:
            raise forms.ValidationError('Roll number should be greater than 0')

        # Validate Email
        print('Validating Email')
        email = cleaned_data.get('email')
        if email and not email.endswith('@gmail.com'):
            raise forms.ValidationError('Email extension should be @gmail.com')

        return cleaned_data


    
