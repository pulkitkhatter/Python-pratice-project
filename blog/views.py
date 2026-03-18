from django.shortcuts import render

def home(request):
    posts=[
        {'title':'First Post','content':"this is my first post"},
        {'title':'second Post','content':"this is my second post"},
        {'title':'third Post','content':"this is my third post"},
    ]
    return render(request,'blog/home.html',{'posts':posts})

def about(request):
    return render(request,'blog/about.html')

def contact(request):
    return render(request, 'blog/contact.html')