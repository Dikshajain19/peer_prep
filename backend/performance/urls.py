from django.urls import path
from .views import UserPerformanceView

urlpatterns = [
    path('', UserPerformanceView.as_view()),
]