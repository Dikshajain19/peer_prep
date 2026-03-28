from rest_framework import serializers
from .models import Match, MatchQuestion


class MatchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Match
        fields = '__all__'


class MatchQuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = MatchQuestion
        fields = ['id', 'question']