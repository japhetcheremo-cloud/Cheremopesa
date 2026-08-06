from django.db import models
from django.contrib.auth.models import User


# ==========================================
# USER PROFILE
# ==========================================

class UserProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="profile"
    )

    phone_number = models.CharField(
        max_length=20,
        blank=True
    )

    balance = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0.00
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.user.username


# ==========================================
# SPORTS
# ==========================================

class Sport(models.Model):

    name = models.CharField(
        max_length=100
    )

    icon = models.CharField(
        max_length=10,
        blank=True
    )

    is_active = models.BooleanField(
        default=True
    )

    def __str__(self):
        return self.name


# ==========================================
# MATCH
# ==========================================

class Match(models.Model):

    sport = models.ForeignKey(
        Sport,
        on_delete=models.CASCADE,
        related_name="matches"
    )

    home_team = models.CharField(
        max_length=100
    )

    away_team = models.CharField(
        max_length=100
    )

    start_time = models.DateTimeField()

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return (
            f"{self.home_team} vs "
            f"{self.away_team}"
        )


# ==========================================
# MARKET
# ==========================================

class Market(models.Model):

    match = models.ForeignKey(
        Match,
        on_delete=models.CASCADE,
        related_name="markets"
    )

    name = models.CharField(
        max_length=100
    )

    is_active = models.BooleanField(
        default=True
    )

    def __str__(self):
        return (
            f"{self.match} - "
            f"{self.name}"
        )


# ==========================================
# ODDS
# ==========================================

class Odd(models.Model):

    market = models.ForeignKey(
        Market,
        on_delete=models.CASCADE,
        related_name="odds"
    )

    name = models.CharField(
        max_length=100
    )

    value = models.DecimalField(
        max_digits=6,
        decimal_places=2
    )

    is_active = models.BooleanField(
        default=True
    )

    def __str__(self):
        return (
            f"{self.name} - "
            f"{self.value}"
        )


# ==========================================
# WALLET TRANSACTIONS
# ==========================================

class WalletTransaction(models.Model):

    TRANSACTION_TYPES = [

        ("deposit", "Deposit"),

        ("withdrawal", "Withdrawal"),

        ("bet", "Bet"),

        ("payout", "Payout"),

        ("refund", "Refund"),

    ]


    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="wallet_transactions"
    )


    transaction_type = models.CharField(
        max_length=20,
        choices=TRANSACTION_TYPES
    )


    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )


    balance_after = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )


    reference = models.CharField(
        max_length=100,
        unique=True
    )


    description = models.CharField(
        max_length=255,
        blank=True
    )


    created_at = models.DateTimeField(
        auto_now_add=True
    )


    class Meta:

        ordering = [
            "-created_at"
        ]


    def __str__(self):

        return (
            f"{self.user.username} - "
            f"{self.transaction_type} - "
            f"{self.amount}"
        )