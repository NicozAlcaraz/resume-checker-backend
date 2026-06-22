from rest_framework import serializers
from .models import Resume, Analysis


class AnalysisSerializer(serializers.ModelSerializer):
    class Meta:
        model = Analysis
        fields = [
            'id', 'job_description', 'overall_score', 'contact_info_score',
            'sections_score', 'experience_quality_score', 'keyword_match_score',
            'formatting_score', 'achievements_score', 'detailed_feedback', 'analyzed_at'
        ]


class ResumeSerializer(serializers.ModelSerializer):
    analysis = AnalysisSerializer(read_only=True)

    class Meta:
        model = Resume
        fields = ['id', 'file', 'status', 'uploaded_at', 'analysis']
        read_only_fields = ['id', 'status', 'uploaded_at']