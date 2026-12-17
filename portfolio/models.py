from django.db import models

class Profile(models.Model):
    full_name = models.CharField(max_length=120, default="Your Name")
    headline = models.CharField(max_length=180, blank=True, help_text="Example: Mechanical Engineer | Django Developer")
    short_bio = models.TextField(blank=True)
    about = models.TextField(blank=True)
    profile_picture = models.ImageField(upload_to="profile/", blank=True, null=True)
    resume = models.FileField(upload_to="resume/", blank=True, null=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=30, blank=True)
    location = models.CharField(max_length=120, blank=True)
    availability = models.CharField(max_length=120, blank=True, help_text="Example: Open to opportunities")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Portfolio profile"
        verbose_name_plural = "Portfolio profile"

    def __str__(self):
        return self.full_name

class Skill(models.Model):
    name = models.CharField(max_length=80)
    category = models.CharField(max_length=80, blank=True, help_text="Example: Technical, Software, Soft skills")
    proficiency = models.PositiveSmallIntegerField(default=75, help_text="Enter a value from 1 to 100")
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "name"]

    def __str__(self):
        return self.name

class Education(models.Model):
    qualification = models.CharField(max_length=150)
    institution = models.CharField(max_length=180)
    location = models.CharField(max_length=120, blank=True)
    score = models.CharField(max_length=50, blank=True, help_text="Example: 8.0 CGPA")
    start_year = models.CharField(max_length=10, blank=True)
    end_year = models.CharField(max_length=10, blank=True)
    description = models.TextField(blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["-end_year", "display_order"]

    def __str__(self):
        return f"{self.qualification} - {self.institution}"

class Experience(models.Model):
    role = models.CharField(max_length=150)
    organization = models.CharField(max_length=180)
    location = models.CharField(max_length=120, blank=True)
    start_date = models.CharField(max_length=30, blank=True)
    end_date = models.CharField(max_length=30, blank=True, help_text="Use Present for a current role")
    description = models.TextField(blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "-id"]

    def __str__(self):
        return f"{self.role} - {self.organization}"

class Project(models.Model):
    title = models.CharField(max_length=160)
    summary = models.CharField(max_length=250, blank=True)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to="projects/", blank=True, null=True)
    technologies = models.CharField(max_length=250, blank=True, help_text="Separate items with commas")
    project_url = models.URLField(blank=True)
    display_order = models.PositiveIntegerField(default=0)
    featured = models.BooleanField(default=False)

    class Meta:
        ordering = ["display_order", "-id"]

    def __str__(self):
        return self.title

class Certification(models.Model):
    name = models.CharField(max_length=160)
    issuer = models.CharField(max_length=160, blank=True)
    issue_date = models.CharField(max_length=40, blank=True)
    credential_url = models.URLField(blank=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class SocialLink(models.Model):
    platform = models.CharField(max_length=60)
    url = models.URLField()
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "platform"]

    def __str__(self):
        return self.platform

class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=180)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name}: {self.subject}"
