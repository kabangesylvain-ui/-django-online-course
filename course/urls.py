from django.urls import path
from . import views

app_name = 'course'

urlpatterns = [
    path('', views.index, name='index'),
    path('course/<int:course_id>/', views.course_details, name='course_details'),
    path('exam/<int:lesson_id>/submit/', views.submit, name='submit_exam'),
    path('exam/<int:lesson_id>/result/', views.show_exam_result, name='show_exam_result'),
]