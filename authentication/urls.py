from django.urls import path, include
# from django.contrib.auth import views as auth_views
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("", views.home, name = "home"),
    path("sign-up/", views.sign_up, name = "sign_up"),
    path("accounts/", include("django.contrib.auth.urls")),    
    path("profile/", views.profile, name = "profile"),
    path("no_permission/", views.no_permission, name = "no_permission") ,

    # The following 2 lines were commented out since we have removed the 2 functions in views.py file
    # path("admin-dashboard", views.admin_dashboard, name = "admin_dashboard"),
    # path("manager-page", views.manager_page, name = "manager_page"), 
     
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)


