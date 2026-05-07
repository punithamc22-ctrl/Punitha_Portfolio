# FILE: portfolio/views.py

from django.shortcuts import render, redirect

from .models import Project, Contact


def home(request):

    projects = Project.objects.all()

    return render(request, 'home.html', {
        'projects': projects
    })


def contact(request):

    if request.method == 'POST':

        name = request.POST.get('name')

        email = request.POST.get('email')

        message = request.POST.get('message')

        Contact.objects.create(
            name=name,
            email=email,
            message=message
        )

        return redirect('/contact/')

    return render(request, 'contact.html')