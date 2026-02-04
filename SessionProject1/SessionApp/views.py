from django.shortcuts import render

# Create your views here.
def home_view(request):
    return render(request,'testapp/index.html')

from SessionApp.forms import AddItemForm
def add_item_view(request):
    print(request.COOKIES)
    form = AddItemForm()
    response =  render(request,'testapp/additem.html',{'form':form})
    if request.method == 'POST':
        form = AddItemForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['itemname']
            quantity = form.cleaned_data['quantity']
            response.set_cookie(name,quantity)
    return response

def display_items_view(request):
    return render(request,'testapp/displayitems.html')