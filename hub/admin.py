from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from .models import PremiumTool
from .models import Profile, UserFile, PremiumPlan, PaymentRequest


# ==================== مدیریت پروفایل‌ها ====================
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "is_premium_status", "premium_expires_at", "total_uploads", "phone")
    list_filter = ("is_premium", "premium_expires_at")
    search_fields = ("user__username", "user__email", "phone")
    list_editable = ("premium_expires_at", "total_uploads")
    readonly_fields = ("user",)

    @admin.display(description="وضعیت پریمیوم", boolean=False)
    def is_premium_status(self, obj):
        if obj.is_premium_active:
            return format_html('<span style="color: green; font-weight: bold;">👑 فعال</span>')
        return format_html('<span style="color: gray;">🆓 رایگان</span>')


# ==================== مدیریت فایل‌های آپلود شده ====================
@admin.register(UserFile)
class UserFileAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "file_name", "file_size", "is_public_badge", "public_slug", "uploaded_at")
    list_filter = ("is_public", "uploaded_at")
    search_fields = ("user__username", "file", "public_slug")
    readonly_fields = ("uploaded_at",)

    @admin.display(description="نام فایل")
    def file_name(self, obj):
        import os
        try:
            return os.path.basename(obj.file.name.replace("\\", "/"))
        except Exception:
            return "نامشخص"

    @admin.display(description="حجم")
    def file_size(self, obj):
        try:
            size = obj.file.size
            if size < 1024:
                return f"{size} B"
            elif size < 1024 * 1024:
                return f"{size / 1024:.1f} KB"
            return f"{size / (1024 * 1024):.1f} MB"
        except Exception:
            return "خراب"

    @admin.display(description="لینک عمومی", boolean=True)
    def is_public_badge(self, obj):
        return obj.is_public

# admin.py


@admin.register(PremiumTool)
class PremiumToolAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "is_active",
        "is_premium",
        
    )

    list_filter = (
        "is_active",
        "is_premium",
        "is_cyber",
    )

    search_fields = (
        "title",
        "description",
    )

    prepopulated_fields = {
        "slug": ("title",)
    }
# ==================== مدیریت پلن‌های پریمیوم ====================
# ==================== مدیریت پلن‌های پریمیوم ====================
@admin.register(PremiumPlan)
class PremiumPlanAdmin(admin.ModelAdmin):
    # ✅ فیلد اصلی price رو گذاشتیم تا بشه از تو لیست ویرایشش کرد
    list_display = ("name", "price", "duration_days", "is_active")
    list_filter = ("is_active", "name")
    list_editable = ("price", "duration_days", "is_active")
# ==================== مدیریت رسیدهای پرداخت (تأیید/رد) ====================
@admin.register(PaymentRequest)
class PaymentRequestAdmin(admin.ModelAdmin):
    list_display = ("user", "plan", "status_colored", "created_at", "receipt_link")
    list_filter = ("status", "plan", "created_at")
    search_fields = ("user__username", "user__email")
    readonly_fields = ("user", "plan", "receipt", "note", "created_at", "reviewed_at")
    
    # اضافه کردن اکشن‌های دسته‌جمعی
    actions = ["approve_requests", "reject_requests"]

    @admin.display(description="وضعیت")
    def status_colored(self, obj):
        if obj.status == "approved":
            return format_html('<span style="color: green; font-weight: bold;">✅ تأیید شده</span>')
        elif obj.status == "rejected":
            return format_html('<span style="color: red; font-weight: bold;">❌ رد شده</span>')
        return format_html('<span style="color: orange; font-weight: bold;">⏳ در انتظار</span>')

    @admin.display(description="رسید")
    def receipt_link(self, obj):
        if obj.receipt:
            return format_html('<a href="{}" target="_blank">👁️ مشاهده رسید</a>', obj.receipt.url)
        return "-"

    # اکشن تأیید دسته‌جمعی
    @admin.action(description="✅ تأیید رسیدهای انتخاب شده (فعال‌سازی پریمیوم)")
    def approve_requests(self, request, queryset):
        count = 0
        for req in queryset.filter(status="pending"):
            req.approve()
            count += 1
        self.message_user(request, f"{count} رسید با موفقیت تأیید و پریمیوم کاربران فعال شد.")

    # اکشن رد دسته‌جمعی
    @admin.action(description="❌ رد کردن رسیدهای انتخاب شده")
    def reject_requests(self, request, queryset):
        count = 0
        for req in queryset.filter(status="pending"):
            req.reject()
            count += 1
        self.message_user(request, f"{count} رسید رد شد.")