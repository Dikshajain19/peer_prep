

# Register your models here.
from django.contrib import admin
from .models import Topic, Question
from .models import Contribution, Question, Topic







@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ['name']


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['title', 'topic', 'difficulty', 'approved']


@admin.register(Contribution)
class ContributionAdmin(admin.ModelAdmin):
    list_display = ['title', 'user', 'topic', 'status']
    list_filter = ['status', 'topic']

    actions = ['approve_contributions', 'reject_contributions']

    def approve_contributions(self, request, queryset):
        for contrib in queryset:
            if contrib.status == 'pending':
                Question.objects.create(
                    title=contrib.title,
                    description=contrib.description,
                    topic=contrib.topic,
                    difficulty=contrib.difficulty,
                    created_by=contrib.user,
                    approved=True,
                    option_a=contrib.option_a,
                    option_b=contrib.option_b,
                    option_c=contrib.option_c,
                    option_d=contrib.option_d,
                    correct_option=contrib.correct_option
                )
                contrib.status = 'approved'
                contrib.save()

    approve_contributions.short_description = "Approve selected contributions"


    def reject_contributions(self, request, queryset):
        queryset.update(status='rejected')

    reject_contributions.short_description = "Reject selected contributions"