from django.shortcuts import render

PROFILE = {
    'name': 'Md. Shakil Khan',
    'role': 'Young Web Creator',
    'bio': 'I am learning to build fun websites with Django!',
    'image': 'portfolio/images/profile.png',
    'email': 'mdshakil.khan8032@gmail.com',
    'social_links': [
        {'label': 'YouTube', 'url': 'https://youtube.com/'},
        {'label': 'GitHub', 'url': 'https://github.com/DevWithShakil'},
        {'label': 'Instagram', 'url': 'https://instagram.com/'},
    ],
    'skills': ['Python', 'HTML', 'CSS', 'Teamwork' 'PHP', "Laravel"],
    'education': [
        {'title': 'BS.c in Computer Science and Engineering', 'place': 'Institute of Science and Technology', 'year': '2023'}
    ],
}

# Create your views here.
def home(request):
    return render(request, 'portfolio/home.html', {'profile': PROFILE})

def education(request):
    return render(request, 'portfolio/education.html', {'profile': PROFILE})

def skills(request):
    return render(request, 'portfolio/skills.html', {'profile': PROFILE})

def contact(request):
    return render(request, 'portfolio/contact.html', {'profile': PROFILE})
