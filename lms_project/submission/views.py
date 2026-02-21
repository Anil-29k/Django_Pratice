from django.shortcuts import render
from rest_framework import viewsets
from .models import Submission
from .serializers import SubmissionSerializer
# Create your views here.
class SubmissionViewSet(viewsets.ModelViewSet):
    queryset=Submission.objects.all()
    serializer_class=SubmissionSerializer