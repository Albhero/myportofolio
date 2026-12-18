from django.urls import path

from main.views import (
    create_experience,
    create_skills,
    delete_experience,
    delete_skills,
    edit_experience,
    edit_skill,
    get_experience_json,
    get_skills_json,
    login_user,
    logout_user,
    register,
    show_experience,
    show_main,
    show_skills,
    toggle_experience_star,
    toggle_star,
)

app_name = "main"

urlpatterns = [
    path("", show_main, name="show_main"),
    path("experience/", show_experience, name="show_experience"),
    path("experience/add/", create_experience, name="create_experience"),
    path("experience/edit/<uuid:experience_id>/", edit_experience, name="edit_experience"),
    path("experience/<uuid:experience_id>/delete/", delete_experience, name="delete_experience"),
    path("experience/<uuid:experience_id>/star/", toggle_experience_star, name="toggle_experience_star"),
    path("api/experience/", get_experience_json, name="get_experience_json"),
    path("skills/", show_skills, name="show_skills"),
    path("skills/add/", create_skills, name="create_skills"),
    path("skills/edit/<uuid:skill_id>/", edit_skill, name="edit_skill"),
    path("skills/<uuid:skills_id>/delete/", delete_skills, name="delete_skills"),
    path("skills/<uuid:skills_id>/star/", toggle_star, name="toggle_star"),
    path("api/skills/", get_skills_json, name="get_skills_json"),
    path("register/", register, name="register"),
    path("login/", login_user, name="login"),
    path("logout/", logout_user, name="logout"),
]
