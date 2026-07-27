from django.contrib import admin
from .models import Course, Lesson, Question, Choix, Submission
from django.contrib.auth.models import User, Group

class ChoiceInline(admin.TabularInline):
    model = Choix
    extra = 3

class QuestionInline(admin.TabularInline):
    model = Question
    extra = 2

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('question_text', 'lesson', 'created_at')
    list_filter = ('lesson',)
    search_fields = ('question_text',)
    inlines = [ChoiceInline]

@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('title', 'course', 'order', 'created_at')
    list_filter = ('course',)
    search_fields = ('title', 'description')
    inlines = [QuestionInline]

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name', 'description')

@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ('user', 'question', 'selected_choice', 'submitted_at')
    list_filter = ('user', 'submitted_at')
    search_fields = ('user__username', 'question__question_text')