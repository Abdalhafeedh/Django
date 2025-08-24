from django.shortcuts import render
from .serializer import UserRegisterSerializer ,UserSerializerNoId, UserSerializer
from .models import User
from rest_framework import generics
from .permissions import   IsStaffUser
from rest_framework.permissions import IsAuthenticated

class UserRegisterView(generics.CreateAPIView):     
    queryset = User.objects.all()
    serializer_class = UserRegisterSerializer

class UserListView(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializerNoId
    permission_classes = [IsAuthenticated, IsStaffUser]  # Allow only authenticated users to access this view

# Retrieve single user (staff only)
class UserDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UserRegisterSerializer
    permission_classes = [IsAuthenticated]  # Allow only authenticated users to access this view

# Update user (Staff only)
class UserUpdateView(generics.UpdateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializerNoId
    permission_classes = [IsAuthenticated]  # Allow only authenticated users to access this view

# Delete user (Staff only)
class UserDeleteView(generics.DestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UserRegisterSerializer
    permission_classes = [IsAuthenticated]  # Allow only authenticated users to access this view