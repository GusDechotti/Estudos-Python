from rest_framework.routers import DefaultRouter
from django.urls import path, include
from kambam_app.views import TaskViewSet

router = DefaultRouter()
router.register(r'tasks', TaskViewSet, basename='task')

urlpatterns = [
    path('', include(router.urls)),
]