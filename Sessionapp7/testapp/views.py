from django.shortcuts import render

# Create your views here.
from testapp.forms import AddItemForm
def add_item_view(request):
    form = AddItemForm()
    if request.method =="POST":
        name = request.POST.get('name')
        request.session['name'] =name
        quantity =request.POST.get('quantity')
        request.session['quantity'] = quantity
        
       
    return render(request,'testapp/add.html',{'form':form})

def display_items_view(request):
    return render(request,'testapp/displayitems.html')
	