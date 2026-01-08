import pandas as pd
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Candidate
from .permissions import IsAdmin, IsStaff, IsCandidate


# -------- Candidate List (ADMIN ONLY) --------
class CandidateListView(APIView):
    permission_classes = [IsAdmin]

    def get(self, request):
        candidates = Candidate.objects.all()
        return Response({"candidates": list(candidates.values())})
        

# -------- Excel Upload (ADMIN + STAFF) --------
class ExcelUploadView(APIView):
    permission_classes = [IsAdmin | IsStaff]

    def post(self, request):
        if 'file' not in request.FILES:
            return Response({"error": "No file uploaded"}, status=400)

        excel_file = request.FILES['file']

        try:
            df = pd.read_excel(excel_file)
        except Exception as e:
            return Response({"error": str(e)}, status=400)

        for _, row in df.iterrows():
            Candidate.objects.create(
                name=row.get('Name', ''),
                email=row.get('Email', ''),
                phone=row.get('Phone Number', ''),
                experience_years=row.get('Number of Years of Experience', 0),
                previous_experience=row.get('Name of Institutes Worked For', {}),
                age=row.get('Age', 0)
            )

        return Response({"message": "Candidates uploaded successfully"}, status=201)


# -------- Candidate Status (Candidate role ONLY) --------
class CandidateStatusView(APIView):
    permission_classes = [IsCandidate]

    def get(self, request):
        try:
            candidate = Candidate.objects.get(email=request.user.email)
        except Candidate.DoesNotExist:
            return Response({"error": "Candidate not found"}, status=404)

        return Response({"status": candidate.status})
