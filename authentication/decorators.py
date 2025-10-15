# Purpose of this file
# This file defines a custom decorator that:
    # Restricts access to certain views,
    # Based on a user’s role (like "admin", "manager", "editor"),
    # Instead of using Django’s built-in permissions or groups.


from django.shortcuts import redirect
from functools import wraps

def role_required(allowed_roles = []):
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            if hasattr(request.user, "profile") and request.user.profile.role in allowed_roles:
                return view_func(request, *args, **kwargs)
            return redirect("homepage")
        return wrapper
    return decorator
    

