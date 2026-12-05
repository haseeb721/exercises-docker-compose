from django.urls import path

from . import views

urlpatterns = [
    path("", views.note_list, name="note_list"),
    path("notes/<int:pk>/", views.note_detail, name="note_detail"),
    path("notes/new/", views.note_create, name="note_create"),
    path("search/", views.search, name="search"),
    path("register/", views.register, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
]
