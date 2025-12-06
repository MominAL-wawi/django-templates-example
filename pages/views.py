from django.shortcuts import render

def index(request):
    context = {
        'name': 'momin alwawi',
        'sid': '120220143',
        'address': 'عنوان الوسطى',
        'email': 'eng.mominwawi@gmail.com'
    }
    return render(request, 'pages/index.html', context)
