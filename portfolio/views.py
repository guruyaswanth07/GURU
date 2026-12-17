from django.contrib import messages
from django.core.mail import mail_admins
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST
from .models import (
    Profile, Skill, Education, Experience, Project,
    Certification, SocialLink, ContactMessage
)

def home(request):
    context = {
        "profile": Profile.objects.first(),
        "skills": Skill.objects.all(),
        "education": Education.objects.all(),
        "experiences": Experience.objects.all(),
        "projects": Project.objects.all(),
        "certifications": Certification.objects.all(),
        "social_links": SocialLink.objects.all(),
    }
    return render(request, "portfolio/home.html", context)

@require_POST
def contact(request):
    name = request.POST.get("name", "").strip()
    email = request.POST.get("email", "").strip()
    subject = request.POST.get("subject", "").strip()
    message = request.POST.get("message", "").strip()

    if not all([name, email, subject, message]) or len(message) > 5000:
        messages.error(request, "Please complete all fields. Message must be under 5000 characters.")
        return redirect("home")

    ContactMessage.objects.create(
        name=name, email=email, subject=subject, message=message
    )
    messages.success(request, "Thank you! Your message has been received.")
    return redirect("home")
