from django.urls import path
from . import views

app_name = "onlinecourse"
urlpatterns = [
    path("", views.course_list, name="course_list"),
    path("courses/<int:course_id>/", views.course_details, name="course_details"),
    path("courses/<int:course_id>/exam/", views.take_exam, name="take_exam"),
    path("results/<int:submission_id>/", views.show_exam_result, name="show_exam_result"),
]
