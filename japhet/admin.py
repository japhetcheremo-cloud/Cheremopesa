from django.contrib import admin

from .models import (
    UserProfile,
    Sport,
    Match,
    Market,
    Odd,
)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "phone_number",
        "balance",
        "created_at",
    )

    search_fields = (
        "user__username",
        "phone_number",
    )


@admin.register(Sport)
class SportAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "icon",
        "is_active",
    )

    list_filter = (
        "is_active",
    )


@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):

    list_display = (
        "home_team",
        "away_team",
        "sport",
        "start_time",
        "is_active",
    )

    list_filter = (
        "sport",
        "is_active",
    )

    search_fields = (
        "home_team",
        "away_team",
    )


@admin.register(Market)
class MarketAdmin(admin.ModelAdmin):

    list_display = (
        "match",
        "name",
        "is_active",
    )

    list_filter = (
        "is_active",
    )


@admin.register(Odd)
class OddAdmin(admin.ModelAdmin):

    list_display = (
        "market",
        "name",
        "value",
        "is_active",
    )

    list_filter = (
        "is_active",
    )