from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q

from .models import MatchResult


class UserPerformanceView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        matches = MatchResult.objects.filter(
            Q(player1=user) | Q(player2=user)
        ).order_by('created_at')

        total_matches = matches.count()

        wins = matches.filter(winner=user).count()
        losses = total_matches - wins

        # 📈 graph data
        performance_trend = []

        for match in matches:
            if match.player1 == user:
                score = match.player1_score
            else:
                score = match.player2_score

            performance_trend.append({
                "match_id": match.match.id,
                "score": score,
                "date": match.created_at
            })

        return Response({
            "total_matches": total_matches,
            "wins": wins,
            "losses": losses,
            "win_rate": (wins / total_matches * 100) if total_matches > 0 else 0,
            "performance_trend": performance_trend
        })