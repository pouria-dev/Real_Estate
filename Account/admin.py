from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import MyUser


@admin.register(MyUser)
class MyUserAdmin(UserAdmin):

    model = MyUser

    list_display = (
        "phone_number",
        "full_name",
        "role",
        "is_verified",
        "is_staff",
        "is_active",
        "created_at",
    )

    list_filter = (
        "role",
        "is_verified",
        "is_staff",
        "is_active",
    )

    search_fields = ("phone_number", "full_name")
    ordering = ("-created_at",)

    fieldsets = (
        (None, {
            "fields": ("phone_number", "password")
        }),
        ("اطلاعات شخصی", {
            "fields": ("full_name", "avatar", "date_of_birth")
        }),
        ("نقش و تایید", {
            "fields": ("role", "is_verified")
        }),
        ("دسترسی‌ها", {
            "fields": (
                "is_active",
                "is_staff",
                "is_superuser",
                "groups",
                "user_permissions",
            )
        }),
    )

    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": (
                "phone_number",
                "password1",
                "password2",
                "full_name",
                "role",
                "is_staff",
                "is_active",
            ),
        }),
    )

    readonly_fields = ("created_at",)