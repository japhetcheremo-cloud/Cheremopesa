from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages

from .models import (
    UserProfile,
    Sport,
    Odd,
)


# ==========================================
# REGISTRATION
# ==========================================

def register(request):

    if request.method == "POST":

        username = request.POST.get(
            "username",
            ""
        ).strip()

        phone_number = request.POST.get(
            "phone_number",
            ""
        ).strip()

        password = request.POST.get(
            "password",
            ""
        )

        confirm_password = request.POST.get(
            "confirm_password",
            ""
        )


        if not username or not phone_number or not password:

            messages.error(
                request,
                "Please fill in all fields."
            )

            return redirect("register")


        if password != confirm_password:

            messages.error(
                request,
                "Passwords do not match."
            )

            return redirect("register")


        if User.objects.filter(
            username=username
        ).exists():

            messages.error(
                request,
                "Username already exists."
            )

            return redirect("register")


        user = User.objects.create_user(
            username=username,
            password=password
        )


        UserProfile.objects.create(
            user=user,
            phone_number=phone_number
        )


        login(
            request,
            user
        )


        return redirect(
            "dashboard"
        )


    return render(
        request,
        "japhet/register.html"
    )


# ==========================================
# LOGIN
# ==========================================

def user_login(request):

    if request.method == "POST":

        username = request.POST.get(
            "username",
            ""
        ).strip()

        password = request.POST.get(
            "password",
            ""
        )


        user = authenticate(
            request,
            username=username,
            password=password
        )


        if user is not None:

            login(
                request,
                user
            )

            return redirect(
                "dashboard"
            )


        messages.error(
            request,
            "Invalid username or password."
        )


    return render(
        request,
        "japhet/login.html"
    )


# ==========================================
# LOGOUT
# ==========================================

def user_logout(request):

    logout(request)

    return redirect(
        "login"
    )


# ==========================================
# MAIN DASHBOARD
# ==========================================

def dashboard(request):

    if not request.user.is_authenticated:

        return redirect(
            "login"
        )


    sports = Sport.objects.filter(
        is_active=True
    ).prefetch_related(
        "matches__markets__odds"
    )


    return render(
        request,
        "japhet/dashboard.html",
        {
            "sports": sports,
        }
    )
def aviator(request):
    return render(request, "japhet/aviator.html")

# ==========================================
# ADD TO BETSLIP
# ==========================================

def add_to_betslip(request):

    if not request.user.is_authenticated:

        return JsonResponse(
            {
                "success": False,
                "message": "Please login first."
            },
            status=401
        )


    if request.method != "POST":

        return JsonResponse(
            {
                "success": False,
                "message": "Invalid request."
            },
            status=400
        )


    odd_id = request.POST.get(
        "odd_id"
    )


    if not odd_id:

        return JsonResponse(
            {
                "success": False,
                "message": "No odd selected."
            },
            status=400
        )


    try:

        odd = Odd.objects.select_related(
            "market__match"
        ).get(
            id=odd_id,
            is_active=True
        )

    except Odd.DoesNotExist:

        return JsonResponse(
            {
                "success": False,
                "message":
                    "Selection is no longer available."
            },
            status=404
        )


    betslip = request.session.get(
        "betslip",
        []
    )


    # Prevent duplicate selections

    already_exists = any(
        str(item["odd_id"]) ==
        str(odd.id)

        for item in betslip
    )


    if not already_exists:

        betslip.append(
            {
                "odd_id": odd.id,

                "name": odd.name,

                "value": str(
                    odd.value
                ),

                "match": str(
                    odd.market.match
                ),

                "market": odd.market.name,
            }
        )


    request.session["betslip"] = betslip

    request.session.modified = True


    return JsonResponse(
        {
            "success": True,

            "betslip": betslip,

            "count": len(
                betslip
            ),
        }
    )


# ==========================================
# REMOVE FROM BETSLIP
# ==========================================

def remove_from_betslip(request):

    if not request.user.is_authenticated:

        return JsonResponse(
            {
                "success": False,
                "message": "Please login first."
            },
            status=401
        )


    if request.method != "POST":

        return JsonResponse(
            {
                "success": False,
                "message": "Invalid request."
            },
            status=400
        )


    odd_id = request.POST.get(
        "odd_id"
    )


    betslip = request.session.get(
        "betslip",
        []
    )


    betslip = [
        item

        for item in betslip

        if str(item["odd_id"]) !=
        str(odd_id)
    ]


    request.session["betslip"] = betslip

    request.session.modified = True


    return JsonResponse(
        {
            "success": True,

            "betslip": betslip,

            "count": len(
                betslip
            ),
        }
    )


# ==========================================
# CLEAR BETSLIP
# ==========================================

def clear_betslip(request):

    if not request.user.is_authenticated:

        return JsonResponse(
            {
                "success": False,
                "message": "Please login first."
            },
            status=401
        )


    if request.method != "POST":

        return JsonResponse(
            {
                "success": False,
                "message": "Invalid request."
            },
            status=400
        )


    request.session["betslip"] = []

    request.session.modified = True


    return JsonResponse(
        {
            "success": True
        }
    )


# ==========================================
# GET BETSLIP
# ==========================================

def get_betslip(request):

    if not request.user.is_authenticated:

        return JsonResponse(
            {
                "success": False,
                "message": "Please login first."
            },
            status=401
        )


    betslip = request.session.get(
        "betslip",
        []
    )


    return JsonResponse(
        {
            "success": True,

            "betslip": betslip,

            "count": len(
                betslip
            ),
        }
    )
# ==========================================
# WALLET
# ==========================================

def wallet(request):

    if not request.user.is_authenticated:

        return redirect("login")

    profile = request.user.profile

    transactions = request.user.wallet_transactions.all()[:50]

    return render(
        request,
        "japhet/wallet.html",
        {
            "profile": profile,
            "transactions": transactions,
        }
    )