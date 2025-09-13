# users/permissions.py
from rest_framework.permissions import BasePermission

class IsExpert(BasePermission):
    message = "Expert privilege required."

    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated:
            return False
        # works if your custom User has a "role" field
        return getattr(user, 'role', None) == 'expert'
