from django import forms

class StudentForms(forms.Form):
    name = forms.CharField(max_length=100)
    rollno = forms.IntegerField()
    email = forms.EmailField()
    feedback = forms.CharField(widget=forms.Textarea)

    def clean_name(self):
        print('Validating name field')
        inputname = self.cleaned_data.get('name')
        if len(inputname) < 4:
            raise forms.ValidationError(
                'The minimum number of characters in the name field should be 4'
            )
        return inputname

    def clean_rollno(self):
        print('Validating rollno field')
        inputrollno = self.cleaned_data.get('rollno')
        if inputrollno <= 0:
            raise forms.ValidationError('Roll number must be a positive number')
        return inputrollno

    def clean_email(self):
        print('Validating email field')
        inputemail = self.cleaned_data.get('email')
        return inputemail

    def clean_feedback(self):
        print('Validating feedback field')
        inputfeedback = self.cleaned_data.get('feedback')
        if len(inputfeedback) < 10:
            raise forms.ValidationError(
                'Feedback must contain at least 10 characters'
            )
        return inputfeedback

    