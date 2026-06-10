from django.contrib import admin
from django.utils.html import format_html
from .models import Property


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "area",
        "formatted_price",
        "thumbnail",
        "created_at",
    )

    list_filter = (
        "created_at",
    )

    search_fields = (
        "name",
        "description",
    )

    readonly_fields = (
        "created_at",
        "image_preview",
    )

    fieldsets = (
        ("اطلاعات اصلی", {
            "fields": ("name", "price", "area")
        }),
        ("توضیحات", {
            "fields": ("description",)
        }),
        ("تصویر", {
            "fields": ("image", "image_preview")
        }),
        ("اطلاعات ثبت", {
            "fields": ("created_at",),
            "classes": ("collapse",)
        }),
    )

    ordering = ("-created_at",)

    list_per_page = 20

    def formatted_price(self, obj):
        return f"{obj.price:,} تومان"

    formatted_price.short_description = "قیمت"

    def thumbnail(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width:60px; height:60px; '
                'object-fit:cover; border-radius:6px;" />',
                obj.image.url
            )
        return "—"

    thumbnail.short_description = "تصویر"

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="max-width:400px; max-height:300px; '
                'object-fit:cover; border-radius:8px;" />',
                obj.image.url
            )
        return "تصویری آپلود نشده"

    image_preview.short_description = "پیش‌نمایش تصویر"