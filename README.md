# OnlineCourse - Django Final Project

## Setup
1. Create and activate a virtual environment.
2. Install dependencies: `pip install -r requirements.txt`
3. Run migrations: `python manage.py makemigrations onlinecourse`
4. Run: `python manage.py migrate`
5. Create an admin account: `python manage.py createsuperuser`
6. Start the server: `python manage.py runserver`

Open http://127.0.0.1:8000/ and the admin at http://127.0.0.1:8000/admin/.

## Demo content
Create a Course in Django admin, then add Questions and Choices for that course.
Mark one or more choices as correct. The quiz page will calculate the score.

This is a starter project. Replace demo content and verify the rubric-specific
requirements with your instructor's exact instructions before submission.
