from django.shortcuts import render
from drf_spectacular.utils import extend_schema
from rest_framework import viewsets
from rest_framework.views import APIView
from rest_framework_simplejwt.authentication import JWTAuthentication
from users.serializers import LoginRequestSerializer, LoginResponseSerializer
from users.service import AuthService

from project_management.responses import ApiResponse


class LoginView(APIView):
    @extend_schema(request=LoginRequestSerializer, responses=LoginResponseSerializer, tags=["Authentication"])
    def post(SELF, request):
        data = request.data
        return AuthService.register_user(data)


# class RegisterView(APIView):
#     pass


# class ForgetPasswordView(APIView):
#     pass


# class ResetPasswordView(APIView):
#     pass
