from django.shortcuts import render
from django.contrib.auth.decorators import user_passes_test

def page1(request):
    content = "Это контент для страницы 1."
    return render(request, 'flatpage/page1.html', {'content': content})

def page2(request):
    content = "Это контент для страницы 2."
    return render(request, 'flatpage/page2.html', {'content': content})

def is_admin(user):
    return user.is_authenticated and user.is_staff

@user_passes_test(is_admin)
def admin_page(request):
    content = "Это страница доступна только администратору."
    return render(request, 'flatpage/adminpage.html', {'content': content})

