from django.contrib import admin
from .models import (
    Profile, Skill, Education, Experience, Project,
    Certification, SocialLink, ContactMessage
)

admin.site.site_header = "Portfolio Administration"
admin.site.site_title = "Portfolio Admin"
admin.site.index_title = "Manage your portfolio content"

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("full_name", "headline", "email", "updated_at")
    fieldsets = (
        ("Personal details", {"fields": ("full_name", "headline", "short_bio", "about", "profile_picture")}),
        ("Contact and links", {"fields": ("email", "phone", "location", "availability", "resume")}),
    )

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "proficiency", "display_order")
    list_editable = ("proficiency", "display_order")
    list_filter = ("category",)
    search_fields = ("name", "category")

@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("qualification", "institution", "score", "start_year", "end_year")
    search_fields = ("qualification", "institution")

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ("role", "organization", "start_date", "end_date")
    search_fields = ("role", "organization")

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "featured", "display_order")
    list_editable = ("featured", "display_order")
    search_fields = ("title", "technologies")
    list_filter = ("featured",)

@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ("name", "issuer", "issue_date")
    search_fields = ("name", "issuer")

@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    list_display = ("platform", "url", "display_order")

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "created_at", "is_read")
    list_filter = ("is_read", "created_at")
    list_editable = ("is_read",)
    search_fields = ("name", "email", "subject", "message")
    readonly_fields = ("name", "email", "subject", "message", "created_at")
