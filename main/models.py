from django.db import models

class Profile(models.Model):
    name = models.CharField(max_length=120, default="Omkar Kanzode")
    headline = models.CharField(max_length=180, default="Python Full Stack Developer")
    short_bio = models.TextField(blank=True, default="I build responsive web applications using Python and Django.")
    about = models.TextField(blank=True)
    photo = models.ImageField(upload_to="profile/", blank=True, null=True)
    email = models.EmailField(blank=True)
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Profile"
        verbose_name_plural = "Profile"


class Skill(models.Model):
    name = models.CharField(max_length=80)
    category = models.CharField(max_length=80, blank=True, default="Development")
    proficiency = models.PositiveSmallIntegerField(default=75, help_text="Enter a value from 0 to 100.")
    sort_order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "name"]

    def __str__(self):
        return self.name


class Project(models.Model):
    title = models.CharField(max_length=160)
    description = models.TextField()
    image = models.ImageField(upload_to="projects/", blank=True, null=True)
    technologies = models.CharField(max_length=300, help_text="Separate technologies with commas.")
    github_link = models.URLField(blank=True)
    live_link = models.URLField(blank=True)
    featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-featured", "-created_at"]

    def __str__(self):
        return self.title


class Resume(models.Model):
    title = models.CharField(max_length=120, default="Latest Resume")
    file = models.FileField(upload_to="resume/")
    uploaded_at = models.DateTimeField(auto_now=True)
    active = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if self.active:
            Resume.objects.exclude(pk=self.pk).update(active=False)

    def __str__(self):
        return self.title


class Feedback(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=180)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name}: {self.subject}"


class Visitor(models.Model):
    page = models.CharField(max_length=255)
    referrer = models.URLField(blank=True)
    visited_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-visited_at"]

    def __str__(self):
        return f"{self.page} at {self.visited_at:%Y-%m-%d %H:%M}"
