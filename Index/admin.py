from django.contrib import admin
from .models import Property


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "city",
        "area",
        "price",
        "created_at",
    )

    search_fields = (
        "name",
        "city",
        "description",
    )

    list_filter = (
        "city",
        "created_at",
    )

    ordering = ("-created_at",)

    readonly_fields = ("created_at",)