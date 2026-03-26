from django.urls import path

from .views import register_view, login_view, home_view, admin_dashboard_view

urlpatterns = [
    path("register/", register_view, name="register"),
    path("login/", login_view, name="login"),
    path("", home_view, name="homepage"),
    # path("event-details/", eventDetails_view, name="event-details"),
    # path("edit-event/", edit_event_view, name="edit-event"),
    # path("dashboard/", dashboard_view, name="dashboard"),
    path("admin-dashboard/", admin_dashboard_view, name="admin-dashboard")
]