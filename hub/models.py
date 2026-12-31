# hub/models.py
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta
import os

from django.utils.text import slugify
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    image = models.ImageField(upload_to="profiles", null=True, blank=True)
    phone = models.CharField(max_length=20, null=True, blank=True)

    # ---- پریمیوم ----
    is_premium = models.BooleanField(default=False)
    premium_expires_at = models.DateTimeField(null=True, blank=True)
    total_uploads = models.IntegerField(default=0)
    def __str__(self):
        return self.user.username

    @property
    def is_premium_active(self):
        if not self.is_premium:
            return False
        if self.premium_expires_at is None:
            return True
        return self.premium_expires_at > timezone.now()


class PremiumPlan(models.Model):
    """فقط تعریف پلن — بدون user/receipt"""
    PLAN_CHOICES = [
        ("monthly", "ماهانه"),
        ("yearly", "سالانه"),
        ("lifetime", "دائمی"),
    ]
    name = models.CharField(max_length=50, choices=PLAN_CHOICES, unique=True)
    price = models.DecimalField(max_digits=10, decimal_places=0)
    duration_days = models.IntegerField(
        help_text="تعداد روز اعتبار (برای دائمی 0 بذار)"
    )
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.get_name_display()} - {self.price:,} تومان"

    @property
    def is_lifetime(self):
        return self.duration_days == 0


class PaymentRequest(models.Model):
    """درخواست کاربر — جدا از PremiumPlan"""
    STATUS_CHOICES = [
        ("pending", "در انتظار تأیید"),
        ("approved", "تأیید شده"),
        ("rejected", "رد شده"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="payment_requests")
    plan = models.ForeignKey(PremiumPlan, on_delete=models.SET_NULL, null=True)
    receipt = models.ImageField(upload_to="receipts/")
    note = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="pending")
    admin_note = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    reviewed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user.username} - {self.plan} ({self.get_status_display()})"

    def approve(self):
        """تأیید و فعال‌سازی"""
        self.status = "approved"
        self.reviewed_at = timezone.now()
        self.save()

        profile, _ = Profile.objects.get_or_create(user=self.user)
        profile.is_premium = True
        if self.plan.duration_days == 0:
            profile.premium_expires_at = None
        else:
            profile.premium_expires_at = timezone.now() + timedelta(days=self.plan.duration_days)
        profile.save()

    def reject(self):
        self.status = "rejected"
        self.reviewed_at = timezone.now()
        self.save()
        
        
        
        
def user_directory_path(instance, filename):
    # فایل‌ها در مسیر: media/user_<id>/<filename> ذخیره می‌شوند
    return f'user_{instance.user.id}/{filename}'

class UserFile(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='files')
    file = models.FileField(upload_to=user_directory_path)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    is_public = models.BooleanField(default=False)
    public_slug = models.CharField(max_length=10, unique=True, null=True, blank=True)
    def __str__(self):
        return os.path.basename(self.file.name)

    # متد کمکی برای حذف فایل فیزیکی
    def delete(self, *args, **kwargs):
        self.file.delete(save=False) # حذف فایل از دیسک
        super().delete(*args, **kwargs) # حذف رکورد از دیتابیس        
        
        
        
        
        
        
        
        
        
        
        
class PremiumTool(models.Model):
    title = models.CharField(max_length=150, verbose_name="نام ابزار")
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField(verbose_name="توضیحات")
    howto = models.TextField(verbose_name=" نحوه استفاده", null=True, blank=True)

    file = models.FileField(
        upload_to="premium_tools/",
        blank=True,
        null=True,
        verbose_name="فایل دانلودی"
    )

    image = models.ImageField(
        upload_to="premium_tools/images/",
        blank=True,
        null=True,
        verbose_name="تصویر ابزار"
    )

    is_active = models.BooleanField(default=True, verbose_name="فعال")
    is_premium = models.BooleanField(default=True, verbose_name="فقط پریمیوم")
    is_cyber = models.BooleanField(default=False, verbose_name="ابزار سایبری")



    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title, allow_unicode=True)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "ابزار"
        verbose_name_plural = "ابزارهای پریمیوم"