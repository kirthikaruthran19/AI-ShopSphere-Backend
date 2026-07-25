from django.contrib.auth.models import User
from rest_framework import serializers

from .models import UserProfile
from django.contrib.auth.password_validation import validate_password

class RegisterSerializer(serializers.ModelSerializer):

    confirm_password = serializers.CharField(write_only=True)

    class Meta:
        model = User

        fields = [
            "username",
            "email",
            "first_name",
            "last_name",
            "password",
            "confirm_password",
        ]

        extra_kwargs = {
            "password": {"write_only": True},
        }

    def validate_username(self, value):
        value = value.strip()

        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError(
                "Username already exists."
            )

        return value

    def validate_email(self, value):
        value = value.strip().lower()

        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                "Email already exists."
            )

        return value

    def validate_password(self, value):

        if len(value) < 8:
            raise serializers.ValidationError(
                "Password must contain at least 8 characters."
            )

        if not any(c.isupper() for c in value):
            raise serializers.ValidationError(
                "Password must contain one uppercase letter."
            )

        if not any(c.islower() for c in value):
            raise serializers.ValidationError(
                "Password must contain one lowercase letter."
            )

        if not any(c.isdigit() for c in value):
            raise serializers.ValidationError(
                "Password must contain one number."
            )

        special = "!@#$%^&*()_+-=[]{}|;:',.<>?/"

        if not any(c in special for c in value):
            raise serializers.ValidationError(
                "Password must contain one special character."
            )

        return value

    def validate(self, attrs):

        if attrs["password"] != attrs["confirm_password"]:
            raise serializers.ValidationError(
                {
                    "confirm_password":
                        "Passwords do not match."
                }
            )

        return attrs

    def create(self, validated_data):

        validated_data.pop("confirm_password")

        user = User.objects.create_user(
            username=validated_data["username"].strip(),
            email=validated_data["email"].lower(),
            first_name=validated_data.get(
                "first_name",
                "",
            ),
            last_name=validated_data.get(
                "last_name",
                "",
            ),
            password=validated_data["password"],
        )

        return user

    def create(self, validated_data):

        validated_data.pop("confirm_password")

        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data["email"],
            first_name=validated_data.get(
                "first_name",
                "",
            ),
            last_name=validated_data.get(
                "last_name",
                "",
            ),
            password=validated_data["password"],
        )

        return user


class UserProfileSerializer(serializers.ModelSerializer):

    username = serializers.CharField(
        source="user.username",
        read_only=True,
    )

    first_name = serializers.CharField(
        source="user.first_name",
        required=False,
    )

    last_name = serializers.CharField(
        source="user.last_name",
        required=False,
    )

    email = serializers.EmailField(
        source="user.email",
        required=False,
    )

    date_joined = serializers.DateTimeField(
        source="user.date_joined",
        read_only=True,
    )

    class Meta:
        model = UserProfile

        fields = [
            "username",
            "first_name",
            "last_name",
            "email",
            "date_joined",
            "profile_image",
            "phone_number",
            "address",
            "city",
            "state",
            "country",
            "pincode",
        ]

    def update(self, instance, validated_data):

        user_data = validated_data.pop(
            "user",
            {},
        )

        user = instance.user

        user.first_name = user_data.get(
            "first_name",
            user.first_name,
        )

        user.last_name = user_data.get(
            "last_name",
            user.last_name,
        )

        user.email = user_data.get(
            "email",
            user.email,
        )

        user.save()

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        instance.save()

        return instance

class ChangePasswordSerializer(serializers.Serializer):

    old_password = serializers.CharField(write_only=True)

    new_password = serializers.CharField(
        write_only=True,
        validators=[validate_password],
    )

    confirm_password = serializers.CharField(write_only=True)

    def validate(self, attrs):

        if attrs["new_password"] != attrs["confirm_password"]:
            raise serializers.ValidationError(
                {
                    "confirm_password":
                    "Passwords do not match."
                }
            )

        return attrs    