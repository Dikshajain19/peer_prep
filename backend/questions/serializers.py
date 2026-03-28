from rest_framework import serializers
from .models import Topic, Question,Contribution

class TopicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Topic
        fields = '__all__'


class QuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = [
            'id',
            'title',
            'description',
            'topic',
            'difficulty',
            'option_a',
            'option_b',
            'option_c',
            'option_d'
        ]

class ContributionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contribution
        fields = '__all__'
        read_only_fields = ['user', 'status']