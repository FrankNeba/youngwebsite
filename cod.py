import os
import re

def parse_templates_and_create_files(code_content):
    """
    Parse the HTML templates from the code content and create respective files
    """
    # Define the template patterns
    template_pattern = r'<!-- ===== (templates/[\w/]+\.html) ===== -->\n(.*?)(?=\n<!-- ===== |\Z)'
    
    # Find all templates in the code
    templates = re.findall(template_pattern, code_content, re.DOTALL)
    
    # Create templates directory structure
    base_dirs = [
        'templates',
        'templates/pages', 
        'templates/blog'
    ]
    
    for dir_path in base_dirs:
        os.makedirs(dir_path, exist_ok=True)
    
    # Process each template
    for template_path, template_content in templates:
        # Clean up the template content
        template_content = template_content.strip()
        
        # Write to file
        with open(template_path, 'w', encoding='utf-8') as f:
            f.write(template_content)
        
        print(f"Created: {template_path}")
    
    print(f"\nSuccessfully created {len(templates)} template files!")

def create_django_project_structure():
    """
    Create additional Django project structure files
    """
    # Create basic Django files
    django_files = {
        'manage.py': '''#!/usr/bin/env python
import os
import sys

if __name__ == "__main__":
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "younghearts.settings")
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)
''',
        
        'younghearts/__init__.py': '',
        
        'younghearts/settings.py': '''
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'your-secret-key-here'

DEBUG = True

ALLOWED_HOSTS = []

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'pages',
    'blog',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'younghearts.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
''',
        
        'younghearts/urls.py': '''
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('pages.urls')),
    path('blog/', include('blog.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
''',
        
        'younghearts/wsgi.py': '''
import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'younghearts.settings')
application = get_wsgi_application()
''',
        
        'pages/__init__.py': '',
        'pages/apps.py': '''
from django.apps import AppConfig

class PagesConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'pages'
''',
        
        'pages/urls.py': '''
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('programs/', views.programs, name='programs'),
    path('resources/', views.resources, name='resources'),
    path('contact/', views.contact, name='contact'),
]
''',
        
        'pages/views.py': '''
from django.shortcuts import render

def home(request):
    context = {
        'programs': [],  # Add your programs data
        'latest_posts': [],  # Add your blog posts data
    }
    return render(request, 'pages/home.html', context)

def about(request):
    context = {
        'team_members': [],  # Add your team data
    }
    return render(request, 'pages/about.html', context)

def programs(request):
    context = {
        'programs': [],  # Add your programs data
    }
    return render(request, 'pages/programs.html', context)

def resources(request):
    context = {
        'resources': [],  # Add your resources data
        'resource_types': [],  # Add resource types
    }
    return render(request, 'pages/resources.html', context)

def contact(request):
    context = {
        'form': None,  # Add your contact form
    }
    return render(request, 'pages/contact.html', context)
''',
        
        'blog/__init__.py': '',
        'blog/apps.py': '''
from django.apps import AppConfig

class BlogConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'blog'
''',
        
        'blog/urls.py': '''
from django.urls import path
from . import views

urlpatterns = [
    path('', views.blog_list, name='blog_list'),
    path('<slug:slug>/', views.blog_detail, name='blog_detail'),
]
''',
        
        'blog/views.py': '''
from django.shortcuts import render, get_object_or_404

def blog_list(request):
    context = {
        'posts': [],  # Add your blog posts
        'categories': [],  # Add categories
        'tags': [],  # Add tags
        'query': request.GET.get('q', ''),
    }
    return render(request, 'blog/blog_list.html', context)

def blog_detail(request, slug):
    context = {
        'post': None,  # Add your blog post
        'comments': [],  # Add comments
        'related_posts': [],  # Add related posts
        'form': None,  # Add comment form
    }
    return render(request, 'blog/blog_detail.html', context)
'''
    }
    
    # Create Django app directories
    app_dirs = ['younghearts', 'pages', 'blog']
    for app_dir in app_dirs:
        os.makedirs(app_dir, exist_ok=True)
    
    # Write Django files
    for file_path, content in django_files.items():
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content.strip())
        print(f"Created: {file_path}")
    
    print(f"\nSuccessfully created Django project structure!")

def main():
    """
    Main function to create the complete project structure
    """
    # Read the code from code.txt
    try:
        with open('code1.txt', 'r', encoding='utf-8') as f:
            code_content = f.read()
    except FileNotFoundError:
        print("Error: code.txt file not found!")
        return
    
    print("Starting to create project structure...")
    
    # Create template files
    parse_templates_and_create_files(code_content)
    
    # Create Django project structure
    create_django_project_structure()
    
    print("\n" + "="*50)
    print("Project structure created successfully!")
    print("="*50)
    print("\nNext steps:")
    print("1. Install Django: pip install django")
    print("2. Run migrations: python manage.py migrate")
    print("3. Create superuser: python manage.py createsuperuser")
    print("4. Run development server: python manage.py runserver")
    print("\nYour templates are ready in the 'templates' folder!")

if __name__ == "__main__":
    main()