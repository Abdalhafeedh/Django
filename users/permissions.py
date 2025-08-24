from rest_framework import permissions

class IsStaffUser(permissions.BasePermission):
    """
    Allow access only to users with role'staff'.
    """

    def has_permission(self, request, view):
      return bool(request.user and request.user.is_authenticated and request.user.role == 'staff')  