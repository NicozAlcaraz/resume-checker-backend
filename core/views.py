import threading
from rest_framework import views, status, permissions
from rest_framework.response import Response
from .models import Resume, Analysis
from .serializers import ResumeSerializer, AnalysisSerializer
from .services import extract_text_from_pdf


def async_resume_processor(resume_id):
    """
    Background worker function that extracts text using pdfplumber 
    and updates database record state.
    """
    try:
        resume = Resume.objects.get(id=resume_id)
        resume.status = 'PROCESSING'
        resume.save()

        # Read the binary stream of the uploaded file directly
        text_content = extract_text_from_pdf(resume.file.open())

        if text_content:
            resume.extracted_text = text_content
            resume.status = 'COMPLETED'
        else:
            resume.status = 'FAILED'

        resume.save()

    except Exception as e:
        print(f"Async processing failed: {str(e)}")
        try:
            resume = Resume.objects.get(id=resume_id)
            resume.status = 'FAILED'
            resume.save()
        except:
            pass


class ResumeUploadView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, *args, **kwargs):
        serializer = ResumeSerializer(data=request.data)
        if serializer.is_valid():
            resume = serializer.save(user=request.user)

            # Fire parsing routine outside the request-response thread
            threading.Thread(target=async_resume_processor, args=(resume.id,)).start()

            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ResumeDetailView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, pk, *args, **kwargs):
        try:
            resume = Resume.objects.get(pk=pk, user=request.user)
            serializer = ResumeSerializer(resume)
            return Response(serializer.data)
        except Resume.DoesNotExist:
            return Response({"error": "Resume not found."}, status=status.HTTP_404_NOT_FOUND)


class ResumeMatchView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, *args, **kwargs):
        resume_id = request.data.get("resume_id")
        job_description = request.data.get("job_description")

        if not resume_id or not job_description:
            return Response({"error": "Missing parameters."}, status=status.HTTP_400_BAD_REQUEST)

        try:
            resume = Resume.objects.get(id=resume_id, user=request.user)
            if resume.status != 'COMPLETED':
                return Response({"error": "Resume is still processing."}, status=status.HTTP_400_BAD_REQUEST)

            analysis, created = Analysis.objects.get_or_create(resume=resume)
            analysis.job_description = job_description

            # Placeholder matching values before Phase 2 AI implementation
            analysis.keyword_match_score = 60
            analysis.overall_score = 65
            analysis.save()

            return Response(AnalysisSerializer(analysis).data, status=status.HTTP_200_OK)
        except Resume.DoesNotExist:
            return Response({"error": "Resume profile not found."}, status=status.HTTP_404_NOT_FOUND)