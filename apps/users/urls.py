from django.urls import path

from .views import (
    ChangePasswordView,
    CurrentUserView,
    UpdateProfileView,
    UserLoginView,
    UserLogoutView,
    UserRegistrationView,
)

app_name = "users"

urlpatterns = [
    # Authentication
    path("register/", UserRegistrationView.as_view(), name="register"),
    path("login/", UserLoginView.as_view(), name="login"),
    path("logout/", UserLogoutView.as_view(), name="logout"),
    # User Profile
    path("me/", CurrentUserView.as_view(), name="current-user"),
    path("profile/", UpdateProfileView.as_view(), name="update-profile"),
    path("change-password/", ChangePasswordView.as_view(), name="change-password"),
]
