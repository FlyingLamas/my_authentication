from django.shortcuts import render

# Create your views here.

from django.shortcuts import redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth import logout
from django.contrib import messages

# This function handles registration
def sign_up(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
        #     I have commented it out for understanding purpose will tackle this section later.
        #     messages.success(request, "Registration Successful. Welcome!")
            return redirect("home")
        # else:
        #     messages.error(request, "Registration Failed. Check Errors")
    else:
        form = UserCreationForm()
    
    return render(request, "authentication/register.html", {
        "form": form,
    })

# This function is acting like a home for the website.
def home(request):
    request.session["welcome_message"] = "Welcome Back!"    # Here request.session behaves like a dictionary. But it is not a normal dictionary
                                                            # It is a special Django Object that stores sessions data for current user.

    welcome_message = request.session.get("welcome_message", "Hello, User!")    # The 2nd argument is the backup value. if the key does not exist, hwllo user will be returned

    if "welcome_message" in request.session:
        del request.session["welcome_message"]

    return render(request, "authentication/home.html", {
        "message": welcome_message,
    })

# I have commented out protected view function since i dont understand its purpose
# I have also deleted the protectded_page html file. It only had html skeleton. 
# This is the example of protected page, where only logged in users can visit. Others will be directed to login page here.
# def protected_view(request):
#     if not request.user.is_authenticated:   # Here request.user refers to the logged in user.
#         return redirect("login")

#     return render(request, "authentication/protected_page.html")

# This function is no longer needed since we have added LOGOUT_REDIRECT_URL = '/login/' in settings file.
# # For logging out a user
# def logout_view(request):
#     logout(request)     # This is Django's built in logout() function.
#     return redirect("login")


from django.contrib.auth.decorators import login_required
from .forms import UserUpdateForm, ProfileUpdateForm

@login_required
def profile(request):
    if request.method == "POST":
        u_form = UserUpdateForm(request.POST, instance = request.user)
        # request.post means all the data submitted by the user.
        # instance = request.user, tells Django which user we are updating(the currently logged in one)
        # Without instance = request.user, Django would create a new user instead of updating the current one.
        
        p_form = ProfileUpdateForm(request.POST, request.FILES, instance = request.user.profile)
        # request.FILES, hnadles any uploaded files (like a profile picture)
        # instance = request.user.profile, links to the profile object related to that user (assuming a one to one relationship in the Profile model)

        if u_form.is_valid() and p_form.is_valid():
            u_form.save()   # Updates the user model
            p_form.save()   # Updates the profile model

            # messages.success(request, "Your profile has been updated.")
            return redirect("profile")  # redirect avoids re-submitting on refresh
            # This prevents the problem of form resubmission when refreshing the page (known as the POST-Redirect-GET pattern).
        
        # else:
            # messages.error(request, "Correct the errors below.")

    else:
        u_form = UserUpdateForm(instance = request.user)
        p_form = ProfileUpdateForm(instance = request.user.profile)

    context = {
        "u_form": u_form,
        "p_form": p_form,
    }

    return render(request, "authentication/profile.html", context)


# after creating decorators.py file we wrote the following views
# The following decorator is custom made and defined in decorators.py file
# from .decorators import role_required

# @role_required(["admin"])
# def admin_dashboard(request):
#     return render(request, "authentication/admin_dashboard.html")

# @role_required(["manager"])
# def manager_page(request):
#     return render(request, "authentication/manager_page.html")

# The above 2 functions import custom made decorators
# Following method is much simpler to understand for beginners but decorators like used above are more common in advanced level codes
@login_required
def dashboard(request):
    if not hasattr(request.user, "profile"):
        return redirect("home")
    
    role = request.user.profile.role

    if role == "admin":
        return render(request, "authentication/admin_dashboard.html")
    elif role == "manager":
        return render(request, "authentication/manager_page.html")
    else:
        return redirect("no_permission")

# The following function was created for unauthorized users to be directed here.
def no_permission(request):
    return render(request, "authentication/no_permission.html")


