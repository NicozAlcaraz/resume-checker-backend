import uuid
from django.db import models
from django.contrib.auth.models import User


class Resume(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='resumes')
    file = models.FileField(upload_to='resumes/')
    extracted_text = models.TextField(blank=True, null=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('PROCESSING', 'Processing'),
        ('COMPLETED', 'Completed'),
        ('FAILED', 'Failed'),
    ]
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default='PENDING')

    def __str__(self):
        return f"{self.user.username} - {self.uploaded_at.strftime('%Y-%m-%d')}"


class Analysis(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    resume = models.OneToOneField(Resume, on_delete=models.CASCADE, related_name='analysis')
    job_description = models.TextField(blank=True, null=True)

    overall_score = models.IntegerField(default=0)
    contact_info_score = models.IntegerField(default=0)
    sections_score = models.IntegerField(default=0)
    experience_quality_score = models.IntegerField(default=0)
    keyword_match_score = models.IntegerField(default=0)
    formatting_score = models.IntegerField(default=0)
    achievements_score = models.IntegerField(default=0)

    detailed_feedback = models.JSONField(default=dict)
    analyzed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Analysis for {self.resume.id} - Score: {self.overall_score}"