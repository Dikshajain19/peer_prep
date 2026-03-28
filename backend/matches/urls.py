from django.urls import path
from .views import StartMatchView, GetMatchQuestionsView, SubmitMatchAnswerView, MatchResultView

urlpatterns = [
    path('start/', StartMatchView.as_view()),
    path('<int:match_id>/questions/', GetMatchQuestionsView.as_view()),
    path('submit/', SubmitMatchAnswerView.as_view()),
    path('<int:match_id>/result/', MatchResultView.as_view()),
]