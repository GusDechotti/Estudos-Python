from django.shortcuts import render
from rest_framework import viewsets
from .serializers import TaskSerializer
from kambam_app.models import Task

# Create your views here.
class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer