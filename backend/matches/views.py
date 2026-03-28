from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import Match, MatchQuestion, MatchAnswer
from questions.models import Question
import random


class StartMatchView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user

        # Check for waiting match
        match = Match.objects.filter(status='waiting').exclude(player1=user).first()

        if match:
            match.player2 = user
            match.status = 'active'
            match.save()

            # Assign questions
            questions = list(Question.objects.filter(approved=True))
            selected = random.sample(questions, min(5, len(questions)))

            for q in selected:
                MatchQuestion.objects.create(match=match, question=q)

            return Response({
                "message": "Match found",
                "match_id": match.id
            })

        # No match → create one
        match = Match.objects.create(player1=user)

        return Response({
            "message": "Waiting for opponent",
            "match_id": match.id
        })
    

class GetMatchQuestionsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, match_id):
        match_questions = MatchQuestion.objects.filter(match_id=match_id)

        data = []
        for mq in match_questions:
            q = mq.question
            data.append({
                "id": q.id,
                "title": q.title,
                "description": q.description,
                "option_a": q.option_a,
                "option_b": q.option_b,
                "option_c": q.option_c,
                "option_d": q.option_d,
            })

        return Response(data)
    


class SubmitMatchAnswerView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user
        match_id = request.data.get('match_id')
        question_id = request.data.get('question_id')
        selected_option = request.data.get('selected_option')

        try:
            question = Question.objects.get(id=question_id)
        except Question.DoesNotExist:
            return Response({"error": "Question not found"}, status=404)

        selected_option = selected_option.upper()
        is_correct = question.correct_option == selected_option

        MatchAnswer.objects.create(
            match_id=match_id,
            user=user,
            question=question,
            selected_option=selected_option,
            is_correct=is_correct
        )

        return Response({
            "correct": is_correct
        })
    

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404

from matches.models import Match, MatchAnswer
from performance.models import MatchResult


class MatchResultView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, match_id):
        match = get_object_or_404(Match, id=match_id)

        p1_answers = MatchAnswer.objects.filter(match=match, user=match.player1)
        p2_answers = MatchAnswer.objects.filter(match=match, user=match.player2)

        p1_score = sum(a.is_correct for a in p1_answers)
        p2_score = sum(a.is_correct for a in p2_answers)

        # 🎯 Decide winner
        if p1_score > p2_score:
            winner_user = match.player1
            winner_label = "player1"
        elif p2_score > p1_score:
            winner_user = match.player2
            winner_label = "player2"
        else:
            winner_user = None
            winner_label = "draw"

        # 💾 Save result (only once)
        if not MatchResult.objects.filter(match=match).exists():
            MatchResult.objects.create(
                match=match,
                player1=match.player1,
                player2=match.player2,
                player1_score=p1_score,
                player2_score=p2_score,
                winner=winner_user
            )

        return Response({
            "player1_score": p1_score,
            "player2_score": p2_score,
            "winner": winner_label
        })