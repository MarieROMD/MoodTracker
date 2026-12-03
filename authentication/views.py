
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.messages.views import SuccessMessageMixin
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.conf import settings
from django.urls import reverse_lazy
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST
from django.views.generic import CreateView

from .forms import SignUpForm, LoginForm


# def signup(request):
#     if request.user.is_authenticated:
#         return redirect("home")
#
#     if request.method == "POST":
#         form = SignUpForm(request.POST)
#
#         if form.is_valid():
#             user = form.save()
#             login(request, user)
#
#             messages.success(
#                 request,
#                 f"Welcome, {user.username}!"
#             )
#
#             return redirect("entry_create")
#     else:
#         form = SignUpForm()
#
#     return render(
#         request,
#         "registration/signup.html",
#         {"form": form}
#     )


class SignUpView(SuccessMessageMixin, CreateView):
    form_class = SignUpForm
    template_name = "registration/signup.html"
    success_url = reverse_lazy("entry_create")
    success_message = "Welcome! Your account is ready."

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect("home")

        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        return response



class UserLoginView(SuccessMessageMixin,LoginView):

    form_class = LoginForm
    template_name = "registration/login.html"
    redirect_authenticated_user = True
    Success_message = "You are now logged in."


class UserLogoutView(SuccessMessageMixin,LogoutView):
    pass
def profile(request):
    return HttpResponse("Your profile page — coming soon")

def delete_profile(request):
   return redirect("login")