from django.urls import path
from . import views

urlpatterns = [
    # path('signup/', views.signup, name='signup'),
    # path('login/', views.login_view, name='login'),
    # path('logout/', views.logout_view, name='logout'),

path('signup/', views.SignUpView.as_view(), name='signup'),
path('login/', views.UserLoginView.as_view(), name='login'),
path('logout/', views.UserLogoutView.as_view(), name='logout'),

    path('profile/', views.profile, name='profile'),

    path('profile/delete/', views.delete_profile, name='account_delete'),

]