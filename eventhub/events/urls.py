from django.urls import path
from .views import create_event_view, edit_event_view, dashboard_view, eventDetails_view, delete_event


urlpatterns = [
    path("create-event/", create_event_view, name="create-event"),
    path("edit-event/<int:id>", edit_event_view, name="edit-event"),
    path("dashboard/", dashboard_view, name="dashboard"),
    path("event-details/<int:id>", eventDetails_view, name="event-details"),
    path("delete-event/<int:id>", delete_event, name="delete-event")
]


