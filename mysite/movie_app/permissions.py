from multiprocessing.resource_tracker import register

from rest_framework import permissions



class CheckStatus(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.user.status == obj.status:
            return True
        elif request.user.status == 'pro':
            return True



class CheckOwnerReview(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method  in permissions.SAFE_METHODS: # get
            return True
        elif request.user == obj.user:
            return True

