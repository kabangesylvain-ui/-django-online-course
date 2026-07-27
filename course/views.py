from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.db import transaction
from .models import Course, Lesson, Question, Choix, Submission

def index(request):
    courses = Course.objects.all()
    return render(request, 'course/index.html', {'courses': courses})

def course_details(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    return render(request, 'course/course_details_bootstrap.html', {'course': course})

@login_required
def submit(request, lesson_id):
    lesson = get_object_or_404(Lesson, id=lesson_id)
    questions = lesson.questions.all()
    
    if request.method == 'POST':
        score = 0
        total = questions.count()
        
        with transaction.atomic():
            for question in questions:
                selected_choice_id = request.POST.get(f'question_{question.id}')
                if selected_choice_id:
                    selected_choice = get_object_or_404(Choix, id=selected_choice_id)
                    Submission.objects.update_or_create(
                        user=request.user,
                        question=question,
                        defaults={'selected_choice': selected_choice}
                    )
                    if selected_choice.is_correct:
                        score += 1
        
        request.session['exam_score'] = score
        request.session['exam_total'] = total
        
        return redirect('course:show_exam_result', lesson_id=lesson_id)
    
    return render(request, 'course/exam_form.html', {
        'lesson': lesson,
        'questions': questions,
    })

@login_required
def show_exam_result(request, lesson_id):
    lesson = get_object_or_404(Lesson, id=lesson_id)
    
    score = request.session.get('exam_score', 0)
    total = request.session.get('exam_total', 0)
    percentage = (score / total * 100) if total > 0 else 0
    passed = percentage >= 70
    
    submissions = Submission.objects.filter(
        user=request.user,
        question__lesson=lesson
    ).select_related('question', 'selected_choice')
    
    return render(request, 'course/exam_result.html', {
        'lesson': lesson,
        'score': score,
        'total': total,
        'percentage': percentage,
        'passed': passed,
        'submissions': submissions,
    })