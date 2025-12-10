from django.urls import path
from .import views

urlpatterns = [
    path("notes/", views.Create.as_view(), name="note-list"),
    path("notes/delete/<int:pk>/", views.NoteDelete.as_view(), name="detail-note"),
]
