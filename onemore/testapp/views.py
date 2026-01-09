from django.shortcuts import render
def add(request ):
    s = 0
    print(request.GET)
    for  value  in request .GET.values():
        s = s + eval(value)
    response = render(request ,"result.html",context= {'total':s} ) 
    return response  
# Create your views here.
    