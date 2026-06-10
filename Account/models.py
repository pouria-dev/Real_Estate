from django.db import models
from django.contrib.auth.models import (
    AbstractBaseUser,
    BaseUserManager,
    PermissionsMixin,
)


class MyUserManager(BaseUserManager):

    def create_user(self, phone_number, password=None, **extra_fields):
        if not phone_number:
            raise ValueError("Phone number is required")

        user = self.model(phone_number=phone_number, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, phone_number, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)
        return self.create_user(phone_number=phone_number, password=password, **extra_fields)


class MyUser(AbstractBaseUser, PermissionsMixin):

    class Role(models.TextChoices):
        BUYER = 'buyer', 'خریدار'
        OWNER = 'owner', 'مالک'
        AGENT = 'agent', 'مشاور ملکی'

    phone_number = models.CharField(
        verbose_name="شماره موبایل",
        max_length=11,
        unique=True
    )

    full_name = models.CharField(
        verbose_name="نام و نام خانوادگی",
        max_length=100,
        blank=True
    )

    role = models.CharField(
        verbose_name="نقش",
        max_length=10,
        choices=Role.choices,
        default=Role.BUYER
    )

    avatar = models.ImageField(
        verbose_name="تصویر پروفایل",
        upload_to='avatars/',
        null=True,
        blank=True
    )

    is_verified = models.BooleanField(
        verbose_name="تایید شده",
        default=False
    )

    date_of_birth = models.DateField(  # اگه نیاز نداری حذفش کن
        verbose_name="تاریخ تولد",
        blank=True,
        null=True
    )

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    objects = MyUserManager()

    USERNAME_FIELD = "phone_number"
    REQUIRED_FIELDS = []

    def __str__(self):
        return self.full_name or self.phone_number

    @property
    def is_agent(self):
        return self.role == self.Role.AGENT

    @property
    def is_owner(self):
        return self.role == self.Role.OWNER

    class Meta:
        verbose_name = "کاربر"
        verbose_name_plural = "کاربران"