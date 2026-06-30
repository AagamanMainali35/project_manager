from rest_framework import serializers

from apps.users.service import AuthService


class LoginRequestSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField()


class LoginResponseSerializer(serializers.Serializer):
    access = serializers.CharField()
    refresh = serializers.CharField()


class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField()
    email = serializers.EmailField()
    password = serializers.CharField()

    def validate_email(self, value):
        if value:
            return value.strip().lower()
        return value

    def create(self, validated_data):
        validated_data["role"] = self.context.get("role", "member")
        return AuthService.register_user(validated_data)
