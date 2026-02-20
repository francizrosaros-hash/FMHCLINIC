from django.shortcuts import render


def landing_page(request):
    return render(request, 'base/landingpage.html')


def services_page(request):
    return render(request, 'base/services_landing.html')


def aboutus_page(request):
    return render(request, 'base/aboutus.html')


def contact_page(request):
    return render(request, 'base/contact_landing.html')


def login_page(request):
    return render(request, 'base/login.html')


def register_page(request):
    return render(request, 'base/register.html')
