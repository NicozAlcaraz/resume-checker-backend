from django.urls import path
from .views import ResumeUploadView, ResumeDetailView, ResumeMatchView

urlpatterns = [
    path('resumes/upload/', ResumeUploadView.as_view(), name='resume-upload'),
    path('resumes/<uuid:pk>/', ResumeDetailView.as_view(), name='resume-detail'),
    path('analyze/match/', ResumeMatchView.as_view(), name='resume-match'),
]