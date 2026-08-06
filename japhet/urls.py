from django.contrib import admin
from django.urls import path
from japhet import views

urlpatterns = [
    path("admin/", admin.site.urls),

    path(
        "",
        views.dashboard,
        name="dashboard"
    ),

    path(
        "register/",
        views.register,
        name="register"
    ),

    path(
        "login/",
        views.user_login,
        name="login"
    ),

    path(
        "logout/",
        views.user_logout,
        name="logout"
    ),

    path(
        "betslip/add/",
        views.add_to_betslip,
        name="add_to_betslip"
    ),

    path(
        "betslip/remove/",
        views.remove_from_betslip,
        name="remove_from_betslip"
    ),

    path(
        "betslip/clear/",
        views.clear_betslip,
        name="clear_betslip"
    ),

    path(
        "betslip/",
        views.get_betslip,
        name="get_betslip"
    ),

    path(
        "wallet/",
        views.wallet,
        name="wallet"
    ),

    path(
        "aviator/",
        views.aviator,
        name="aviator"
    ),
]