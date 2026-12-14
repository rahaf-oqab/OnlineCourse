
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .models import (
    Course,
    Question,
    Submission,
    SubmittedAnswer,
    Enrollment,
)


def course_list(request):
    courses = Course.objects.all()
    return render(
        request,
        "onlinecourse/course_list.html",
        {"courses": courses}
    )


def course_details(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    return render(
        request,
        "onlinecourse/course_details_bootstrap.html",
        {"course": course}
    )


@login_required
def submit(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    questions = course.questions.prefetch_related("choices").all()

    if request.method == "POST":
        total = questions.count()
        score = 0

        enrollment = Enrollment.objects.filter(
            user=request.user,
            course=course
        ).first()

        submission = Submission.objects.create(
            student=request.user,
            course=course,
            enrollment=enrollment,
            total_questions=total
        )

        for question in questions:
            selected_id = request.POST.get(f"question_{question.id}")

            selected = (
                question.choices.filter(pk=selected_id).first()
                if selected_id else None
            )

            correct = bool(selected and selected.is_correct)

            if correct:
                score += 1

            if selected:
                submission.choices.add(selected)

            SubmittedAnswer.objects.create(
                submission=submission,
                question=question,
                selected_choice=selected,
                is_correct=correct
            )

        submission.score = score
        submission.save(update_fields=["score"])

        return redirect(
            "onlinecourse:show_exam_result",
            course_id=course.id,
            submission_id=submission.id
        )

    return render(
        request,
        "onlinecourse/exam.html",
        {
            "course": course,
            "questions": questions
        }
    )


@login_required
def show_exam_result(request, course_id, submission_id):
    submission = get_object_or_404(
        Submission.objects.select_related(
            "course", "student", "enrollment"
        ).prefetch_related(
            "answers__question",
            "answers__selected_choice",
            "answers__question__choices"
        ),
        pk=submission_id,
        course_id=course_id
    )

    if submission.student_id != request.user.id and not request.user.is_staff:
        messages.error(
            request,
            "You are not allowed to view this result."
        )
        return redirect("onlinecourse:course_list")

    return render(
        request,
        "onlinecourse/exam_result.html",
        {
            "submission": submission,
            "answers": submission.answers.all()
        }
    )
