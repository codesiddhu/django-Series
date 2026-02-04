from django.shortcuts import render
from testapp.forms import NameForm, AgeForm, GfForm

def name_view(request):
    form = NameForm()
    return render(request, 'testapp/name.html', {'form': form})


def age_view(request):
    name = request.GET.get('name')
    request.session['name'] = name

    form = AgeForm()
    return render(request, 'testapp/age.html', {
        'form': form,
        'name': name
    })


def Gf_view(request):
    age = request.GET.get('age')
    request.session['age'] = age

    name = request.session.get('name')

    form = GfForm()
    return render(request, 'testapp/gf.html', {
        'form': form,
        'name': name
    })


def results_view(request):
    gf = request.GET.get('gf')
    request.session['gf'] = gf

    name = request.session.get('name')
    age = request.session.get('age')
    return render(request,'testapp/result.html')

