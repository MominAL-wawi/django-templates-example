from django.shortcuts import render
import datetime

def index(request):
    context = {
        'first_name': 'momin',
        'last_name': ' alwawi',
        'sid': '120220143',
        'address': 'عنوان الوسطى',
        'email': '',
        'dob': datetime.date(2004, 1, 1)
    }
    return render(request, 'pages/index.html', context)
