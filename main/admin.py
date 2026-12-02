from django.contrib import admin
from .models import Profile, Skill, Project, Resume, Feedback, Visitor

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("name", "headline", "email")

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "proficiency", "sort_order")
    list_editable = ("proficiency", "sort_order")
    list_filter = ("category",)

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "featured", "created_at")
    list_editable = ("featured",)
    search_fields = ("title", "description", "technologies")

@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ("title", "uploaded_at", "active")
    list_editable = ("active",)

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "created_at", "is_read")
    list_editable = ("is_read",)
    search_fields = ("name", "email", "subject", "message")

@admin.register(Visitor)
class VisitorAdmin(admin.ModelAdmin):
    list_display = ("page", "visited_at", "referrer")
    readonly_fields = ("page", "visited_at", "referrer")
