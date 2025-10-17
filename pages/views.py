from django.shortcuts import render, redirect
from django.contrib import messages
from .models import TeamMember, Program, Resource
from .forms import ContactForm
from blog.models import BlogPost
from blog.forms import NewsletterForm

def home(request):
    latest_posts = BlogPost.objects.filter(status='published')[:3]
    programs = Program.objects.filter(is_active=True)[:3]
    
    if request.method == 'POST':
        form = NewsletterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you for subscribing to our newsletter!')
            return redirect('home')
    else:
        form = NewsletterForm()
    
    context = {
        'latest_posts': latest_posts,
        'programs': programs,
        'newsletter_form': form,
    }
    return render(request, 'pages/home.html', context)

def about(request):
    team_members = TeamMember.objects.filter(is_active=True)
    context = {'team_members': team_members}
    return render(request, 'pages/about.html', context)

def programs(request):
    programs_list = Program.objects.filter(is_active=True)
    context = {'programs': programs_list}
    return render(request, 'pages/programs.html', context)

def resources(request):
    resources_list = Resource.objects.all()
    resource_type = request.GET.get('type')
    if resource_type:
        resources_list = resources_list.filter(resource_type=resource_type)
    
    context = {
        'resources': resources_list,
        'resource_types': Resource.RESOURCE_TYPES,
    }
    return render(request, 'pages/resources.html', context)

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you for your message. We will get back to you soon!')
            return redirect('contact')
    else:
        form = ContactForm()
    
    context = {'form': form}
    return render(request, 'pages/contact.html', context)


