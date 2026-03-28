from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.core.mail import send_mail
from django.conf import settings

from .models import Topic, Question
from .serializers import TopicSerializer, QuestionSerializer,ContributionSerializer


# 📚 Public: Topics
class TopicListView(generics.ListAPIView):
    queryset = Topic.objects.all()
    serializer_class = TopicSerializer
    permission_classes = [AllowAny]



# ❓ Public: Questions
class QuestionListView(generics.ListAPIView):
    serializer_class = QuestionSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        topic = self.request.query_params.get('topic')
        queryset = Question.objects.filter(approved=True)

        if topic:
            queryset = queryset.filter(topic__name=topic)

        return queryset


# ✅ Protected: Answer submission
class SubmitAnswerView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        question_id = request.data.get('question_id')
        selected_option = request.data.get('selected_option')

        # 🔐 Validation
        if not question_id or not selected_option:
            return Response(
                {"error": "question_id and selected_option are required"},
                status=400
            )

        try:
            question = Question.objects.get(id=question_id)
        except Question.DoesNotExist:
            return Response({"error": "Question not found"}, status=404)

        # 🧠 Normalize input (avoid case issues)
        selected_option = selected_option.upper()

        is_correct = question.correct_option == selected_option

        return Response({
            "correct": is_correct
        })
    

class CreateContributionView(generics.CreateAPIView):
    serializer_class = ContributionSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)



from rest_framework import generics

class CreateContributionView(generics.CreateAPIView):
    serializer_class = ContributionSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        contribution = serializer.save(user=self.request.user)

    
        send_mail(
            subject='New Contribution Submitted',
            message=f'User {self.request.user.username} submitted a question:\n\n'
                    f'Title: {contribution.title}\n'
                    f'Status: {contribution.status}',
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[settings.EMAIL_HOST_USER],  # admin email
            fail_silently=False,
        )