from django.shortcuts import render

# Create your views here.


def index(request):
    
    context={
        
    }
    return render(request,'drag_dropApp/index.html',context)