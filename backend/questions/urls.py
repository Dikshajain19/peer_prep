from django.urls import path
from .views import TopicListView, QuestionListView,SubmitAnswerView,CreateContributionView

urlpatterns = [
    path('topics/', TopicListView.as_view()),
    path('', QuestionListView.as_view()),
    path('submit-answer/', SubmitAnswerView.as_view()),
    path('create_contibution/',CreateContributionView.as_view())
]