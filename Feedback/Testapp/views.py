from django.shortcuts import render
from Testapp.froms import FeedbackFroms
# Create your views here.

def feedback_view (request):
    form = FeedbackFroms()
    return render(request,'Testapp/feedback.html',{'form':form})

def feedback_view2(request):
    submitted = False
    name = ''
    if request.method == 'POST':
        form = FeedbackFroms(request.POST)
        if form.is_valid():
            print('Form validation success and printing feedback information')
            print('*'*58)
            print('Name:',form.cleaned_data['name'])
            print('Roll No:',form.cleaned_data['roll'])
            print('MailID:',form.cleaned_data['email'])
            print('Feedback:',form.cleaned_data['feedback'])
            submitted = True
            name = form.cleaned_data['name']
    form = FeedbackFroms()
    return render(request,'Testapp/feedback2.html',{'form':form,'submitted':submitted,'name':name})