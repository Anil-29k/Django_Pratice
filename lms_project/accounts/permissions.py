from rest_framework.permissions import BasePermission
# from rest_framework import request
class IsInstructor(BasePermission):
    def has_permission(self, request, view):
        return request.user.role=="INSTRUCTOR"