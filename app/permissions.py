from rest_framework.permissions import BasePermission

class IsOwnerOrReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        # O‘qish (GET) hammaga ruxsat
        if request.method in ['GET']:
            return True

        # O‘zgartirish faqat egasiga
        return obj.user == request.user
