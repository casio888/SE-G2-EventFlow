from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from events.utils import get_six_elements
from authentication.utils import get_user_role
import logging

logger =logging.getLogger(__name__)


def index(request: HttpRequest) -> HttpResponse:
    """
    displays the public index page.

    Arguments:
        request (HttpRequest): The HTTP request.

    Returns:
        HttpResponse: The rendered index page.
    """
    event_list = get_six_elements()

    return render(request, "index.html", {"event_list": event_list})


def login_view(request: HttpRequest) -> HttpResponse:
    """
    Authenticate a user and log them in.

    Retrieves the user by email, authenticates the submitted password,
    and logs the user in if the credentials are valid.

    Arguments:
        request (HttpRequest): The HTTP request containing the login data.

    Returns:
        HttpResponse: A redirect to the index page after successful login,
            or the rendered login page with an error message.
    """
    if request.method == "POST":
        user_obj = User.objects.filter(email=request.POST.get("email")).first()
        password = request.POST.get("password")

        if user_obj:
            user = authenticate(request, username=user_obj.username, password=password)

            if user:
                login(request, user)

                return redirect("base:index")

        return render(
            request, "login.html", {"error": "E-Mail oder Passwort ungültig."}
        )

    return render(request, "login.html")


def logout_view(request: HttpRequest) -> HttpResponse:
    """
    Log out the current user.

    Ends the user's authenticated session and redirects to the index page.

    Arguments:
        request (HttpRequest): The HTTP request.

    Returns:
        HttpResponse: A redirect to the index page.
    """
    if request.user.is_authenticated:
        username = request.user.username
        role = get_user_role(request.user)

        logger.info(
            "%s | Logout from account as %s.",
            username,
            role,
        )

    logout(request)
    return redirect("base:index")
