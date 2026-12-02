from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.urls import reverse
from django.utils import timezone
from datetime import timedelta
from .forms import FeedbackForm
from .models import Profile, Project, Resume, Skill, Visitor

def notify_owner(subject, body):
    recipient = getattr(settings, "PORTFOLIO_NOTIFICATION_EMAIL", "")
    if recipient:
        try:
            send_mail(subject, body, settings.DEFAULT_FROM_EMAIL, [recipient], fail_silently=True)
        except Exception:
            # The site should continue working if the mail provider is temporarily unavailable.
            pass

def home(request):
    profile = Profile.objects.first()
    projects = Project.objects.all()
    skills = Skill.objects.all()
    resume = Resume.objects.filter(active=True).first()

    # One notification per browser session, with a 24-hour cooldown.
    last_notice = request.session.get("portfolio_visit_notice")
    now = timezone.now()
    if not last_notice or now - timezone.datetime.fromisoformat(last_notice) > timedelta(hours=24):
        Visitor.objects.create(
            page=request.path[:255],
            referrer=request.META.get("HTTP_REFERER", "")[:500],
        )
        notify_owner(
            "New portfolio visit",
            f"Someone visited your portfolio.\nPage: {request.path}\nTime: {timezone.localtime(now):%d %b %Y, %I:%M %p}\n"
            f"Referrer: {request.META.get('HTTP_REFERER', 'Not available')}\n"
            "No visitor IP address has been stored."
        )
        request.session["portfolio_visit_notice"] = now.isoformat()

    return render(request, "main/home.html", {
        "profile": profile, "projects": projects, "skills": skills, "resume": resume,
        "feedback_form": FeedbackForm(),
    })

def feedback(request):
    if request.method == "POST":
        form = FeedbackForm(request.POST)
        if form.is_valid():
            item = form.save()
            notify_owner(
                f"New portfolio feedback: {item.subject}",
                f"From: {item.name}\nEmail: {item.email}\nSubject: {item.subject}\n\n{item.message}"
            )
            messages.success(request, "Thank you! Your message has been sent.")
        else:
            messages.error(request, "Please check the form and try again.")
    return redirect(reverse("home") + "#contact")
