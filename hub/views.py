# hub/views.py
from django.shortcuts import render, redirect,get_object_or_404
from django.http import JsonResponse, FileResponse, Http404, HttpResponse  # ← HttpResponse اضافه شد
from django.contrib.auth import login, authenticate
from django.contrib.auth.models import User
from django.contrib import messages

from django.contrib.auth.decorators import login_required
from django.template.loader import render_to_string
import time
from django.contrib.auth import logout
from .models import UserFile
from .forms import FileUploadForm, FileRenameForm
import os
from .models import PremiumTool
from django.views.decorators.http import require_POST
from .forms import RegisterForm, LoginForm, EditProfileForm
from .models import Profile
from django.utils import timezone
from django.http import FileResponse, Http404
from django.urls import reverse
@require_POST
def Logout(request):
    logout(request)
    return redirect("hub:hub")
# ---------- کمکی: AJAX یا کامل ----------
def _render_page(request, full_template, fragment_template, context=None):
    context = context or {}
    is_ajax = request.headers.get("X-Requested-With") == "XMLHttpRequest"

    if is_ajax:
        time.sleep(0.5)  # ← برای دیدن لودینگ (بعداً حذف کن)
        html = render_to_string(fragment_template, context, request=request)
        return JsonResponse({"html": html})

    return render(request, full_template, context)


# ---------- صفحه‌ها ----------
@login_required
def hub(request):
    return _render_page(request, "pages/hub.html", "fragments/_hub.html")

@login_required
def files_page(request):
    return _render_page(request, "pages/files.html", "fragments/_files.html")

@login_required
def tools_page(request):
    return _render_page(request, "pages/tools.html", "fragments/_tools.html")


def about_page(request):
    return _render_page(request, "pages/about.html", "fragments/_about.html")


# ---------- API پروفایل (برای هدر) ----------

def hub_data_api(request):
    if not request.user.is_authenticated:
        return JsonResponse({"error": "unauthorized"}, status=401)

    profile = getattr(request.user, "profile", None)
    is_premium = profile.is_premium_active if profile else False

    data = {
        "username": request.user.username,
        "first_name": request.user.first_name or "",
        "last_name": request.user.last_name or "",
        "is_premium": is_premium,
        "image_url": profile.image.url if profile and profile.image else None,
        # ---- این‌ها رو اضافه کن ----
        "is_lifetime": False,
        "expires_at": None,
        "days_left": None,
    }

    if is_premium and profile:
        if profile.premium_expires_at is None:
            data["is_lifetime"] = True
        else:
            data["is_lifetime"] = False
            data["expires_at"] = profile.premium_expires_at.strftime("%Y/%m/%d")
            delta = profile.premium_expires_at - timezone.now()
            data["days_left"] = max(0, delta.days)

    return JsonResponse(data)


# ---------- ثبت‌نام ----------
def Login(request):
    if request.user.is_authenticated:
        return redirect("hub:hub")

    is_ajax = request.headers.get("X-Requested-With") == "XMLHttpRequest"

    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]
            user = authenticate(request, username=username, password=password)

            if user is not None:
                login(request, user)
                if is_ajax:
                    
                    return JsonResponse({"ok": True, "redirect": "/hub/"})
                return redirect("hub:hub")
            else:
                form.add_error(None, "Invalid username or password.")
        if is_ajax:
            
            return JsonResponse({"ok": False, "errors": form.errors}, status=400)
        
    else:
        form = LoginForm()

    # ✅ اینجا از _render_page استفاده کن\
       
    return _render_page(request, "pages/login.html", "fragments/_login.html", {"form": form})
def Register(request):
    if request.user.is_authenticated:
        return redirect("hub:hub")

    is_ajax = request.headers.get("X-Requested-With") == "XMLHttpRequest"

    if request.method == "POST":
        form = RegisterForm(request.POST, request.FILES)
        if form.is_valid():
            cd = form.cleaned_data
            user = User.objects.create_user(
                username=cd["username"],
                first_name=cd["first_name"],
                last_name=cd["last_name"],
                email=cd["email"],
                password=cd["password1"]
            )
            Profile.objects.create(
                user=user,
                image=cd.get("image"),
                phone=cd.get("phone")
            )
            login(request, user)

            if is_ajax:
                return JsonResponse({"ok": True, "redirect": "/hub/"})
            return redirect("hub:hub")

        # ⬇️ خطاهای فرم
        if is_ajax:
            return JsonResponse({"ok": False, "errors": form.errors}, status=400)
    else:
        form = RegisterForm()

    # ⬇️ برای GET، صفحه کامل
    return _render_page(request, "pages/register.html", "fragments/_register.html", {"form": form})
@login_required
def EditProfile(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    is_ajax = request.headers.get("X-Requested-With") == "XMLHttpRequest"

    if request.method == "POST":
        form = EditProfileForm(request.POST, request.FILES, instance=profile, user=request.user)

        if form.is_valid():
            user = request.user
            user.username   = form.cleaned_data["username"]
            user.email      = form.cleaned_data["email"]
            user.first_name = form.cleaned_data["first_name"]
            user.last_name  = form.cleaned_data["last_name"]
            image           = form.cleaned_data["image"]
            if image:
                profile.image = image
            user.save()
            profile.phone = form.cleaned_data["phone"]
            profile.save()

            if is_ajax:
                return JsonResponse({"ok": True})

            messages.success(request, "پروفایل با موفقیت ویرایش شد.")
            return redirect("hub:hub")

        if is_ajax:
            return JsonResponse({"ok": False, "errors": form.errors}, status=400)
    else:
        form = EditProfileForm(instance=profile, user=request.user)
    return _render_page(request, "pages/edit_profile.html", "fragments/_edit_profile.html", {"form": form})
   




# ==================== بخش فایل‌ها (تمیز و یکپارچه) ====================

@login_required
def file_list(request):
    return _render_page(
        request,
        "pages/list.html",
        "fragments/_files.html",
    )


@login_required
def api_file_list(request):
    files = UserFile.objects.filter(user=request.user)
    profile, _ = Profile.objects.get_or_create(user=request.user)
    is_premium = profile.is_premium_active

    MAX_FREE = 5
    if is_premium:
        can_upload = True
        remaining = None
    else:
        remaining = max(0, MAX_FREE - profile.total_uploads)
        can_upload = remaining > 0

    data = []
    for f in files:
        try:
            clean_name = os.path.basename(f.file.name.replace("\\", "/"))
            try:
                file_size = f.file.size
            except Exception:
                file_size = 0

            # ✅ لینک عمومی درست (بر اساس public_slug)
            public_url = request.build_absolute_uri(
                reverse("hub:public_download_page", args=[f.public_slug])
            ) if f.is_public and f.public_slug else None

            # ✅ این ۳ خط باید اینجا باشن (داخل حلقه)
            data.append({
                "id": f.id,
                "name": clean_name,
                "private_url": reverse("hub:api_file_download", args=[f.id]),
                "public_url": public_url,
                "is_public": f.is_public,
                "size": file_size,
                "uploaded_at": f.uploaded_at.strftime("%Y/%m/%d %H:%M"),
                "direct_url": f.file.url,  # لینک مستقیم برای پیش‌نمایش
            })
        except Exception as e:
            print(f"Error: {e}")
            continue

    # ✅ این return باید فقط شامل اطلاعات کلی باشه
    return JsonResponse({
        "files": data,
        "count": len(data),
        "is_premium": is_premium,
        "total_uploads": profile.total_uploads,
        "can_upload": can_upload,
        "remaining": remaining,
    })

@login_required
@require_POST  # ← فقط یک بار!
def api_file_upload(request):
    # چک محدودیت
    profile, _ = Profile.objects.get_or_create(user=request.user)
    if not profile.is_premium_active and profile.total_uploads >= 5:
        return JsonResponse({"ok": False, "error": "🚫 سهمیه ۵ گانه تموم شده!"}, status=400)

    form = FileUploadForm(request.POST, request.FILES, user=request.user)
    if form.is_valid():
        new_file = form.save(commit=False)
        new_file.user = request.user
        new_file.save()

        profile.total_uploads += 1
        profile.save()

        return JsonResponse({
            "ok": True,
            "id": new_file.id,
            "name": os.path.basename(new_file.file.name),
            "total_uploads": profile.total_uploads,
        })
    return JsonResponse(
        {"ok": False, "errors": form.errors.get_json_data()},
        status=400,
    )


@login_required
@require_POST
def api_file_delete(request, pk):
    file_obj = get_object_or_404(UserFile, pk=pk, user=request.user)
    file_obj.delete()
    return JsonResponse({"ok": True, "id": pk})


@login_required
@require_POST
def api_file_rename(request, pk):
    file_obj = get_object_or_404(UserFile, pk=pk, user=request.user)
    new_name = request.POST.get("new_name", "").strip()

    if not new_name:
        return JsonResponse({"ok": False, "error": "نام جدید الزامی است."}, status=400)
    if "/" in new_name or "\\" in new_name:
        return JsonResponse({"ok": False, "error": "نام فایل نامعتبر است."}, status=400)

    try:
        old_path = file_obj.file.path
        new_path = os.path.join(os.path.dirname(old_path), new_name)

        if os.path.exists(new_path) and new_path != old_path:
            return JsonResponse({"ok": False, "error": "فایلی با این نام وجود دارد."}, status=400)

        os.rename(old_path, new_path)
        file_obj.file.name = os.path.join(os.path.dirname(file_obj.file.name), new_name)
        file_obj.save()

        return JsonResponse({"ok": True, "id": pk, "name": new_name})
    except Exception as e:
        return JsonResponse({"ok": False, "error": str(e)}, status=500)


@login_required
def api_file_download(request, pk):
    """دانلود امن — فقط برای صاحب فایل"""
    file_obj = get_object_or_404(UserFile, pk=pk, user=request.user)
    file_path = file_obj.file.path
    if not os.path.exists(file_path):
        raise Http404("فایل پیدا نشد")

    return FileResponse(
        open(file_path, "rb"),
        as_attachment=True,
        filename=os.path.basename(file_path.replace("\\", "/")),
    )


# ==================== بخش لینک عمومی (۱۰ کاراکتری) ====================

@login_required
@require_POST
def set_public_link(request, pk):
    file_obj = get_object_or_404(UserFile, pk=pk, user=request.user)
    slug = request.POST.get("slug", "").strip()

    # اگه خالی بود یعنی کاربر می‌خواد لینک رو حذف کنه
    if not slug:
        file_obj.public_slug = None
        file_obj.is_public = False
        file_obj.save()
        return JsonResponse({"ok": True, "is_public": False})

    # اعتبارسنجی لینک ۱۰ کاراکتری
    if len(slug) != 10:
        return JsonResponse({"ok": False, "error": "لینک باید دقیقاً ۱۰ کاراکتر باشد."}, status=400)
    if not slug.isalnum():
        return JsonResponse({"ok": False, "error": "فقط حروف انگلیسی و اعداد مجاز است."}, status=400)
    
    # چک کردن تکراری نبودن
    if UserFile.objects.filter(public_slug=slug).exclude(pk=pk).exists():
        return JsonResponse({"ok": False, "error": "این لینک قبلاً توسط شخص دیگری گرفته شده است."}, status=400)

    file_obj.public_slug = slug
    file_obj.is_public = True
    file_obj.save()

    public_url = request.build_absolute_uri(reverse("hub:public_download_page", args=[slug]))

    return JsonResponse({
        "ok": True,
        "is_public": True,
        "public_url": public_url,
        "slug": slug
    })


def public_download_page(request, slug):
    """صفحه اختصاصی دانلود عمومی (بدون لاگین)"""
    try:
        file_obj = UserFile.objects.get(public_slug=slug, is_public=True)
    except UserFile.DoesNotExist:
        return render(request, "pages/public_404.html", status=404)
    
    try:
        clean_name = os.path.basename(file_obj.file.name.replace("\\", "/"))
    except Exception:
        clean_name = "file"
    
    try:
        file_size = file_obj.file.size
    except Exception:
        file_size = 0
    
    context = {
        "file": file_obj,
        "clean_name": clean_name,
        "file_size": file_size,
        "owner_name": file_obj.user.username,
        "download_url": reverse("hub:public_download_file", args=[slug]),
    }
    return render(request, "pages/public_download.html", context)


def public_download_file(request, slug):
    """دانلود واقعی فایل از صفحه عمومی"""
    try:
        file_obj = UserFile.objects.get(public_slug=slug, is_public=True)
    except UserFile.DoesNotExist:
        raise Http404("لینک پیدا نشد یا غیرفعال شده است")
    
    try:
        file_path = file_obj.file.path
        if not os.path.exists(file_path):
            raise Http404("فایل روی سرور نیست")
        
        filename = os.path.basename(file_path.replace("\\", "/"))
        
        return FileResponse(
            open(file_path, "rb"),
            as_attachment=True,
            filename=filename,
        )
    except Exception as e:
        return HttpResponse(f"<h1>خطا در باز کردن فایل:</h1><p>{e}</p>")
    
    
    
    
@login_required
def premium_tools_api(request):

    tools = PremiumTool.objects.filter(
        is_active=True
    )

    result = []

    for tool in tools:

        if tool.is_premium and not request.user.profile.is_premium_active:
            continue

        result.append({
            "title": tool.title,
            "description": tool.description,
            "slug": tool.slug,
            "image": tool.image.url if tool.image else None,
            "download_available": bool(tool.file),
            "howto": tool.howto,
            "is_premium": bool(tool.is_premium),
            "is_cyber": bool(tool.is_cyber),
        })

    return JsonResponse({
        "success": True,
        "tools": result
    })
    
    
@login_required
def download_premium_tool(request, slug):

    try:
        tool = PremiumTool.objects.get(
            slug=slug,
            is_active=True
        )
    except PremiumTool.DoesNotExist:
        raise Http404

    if tool.is_premium and not request.user.profile.is_premium_active:
        return JsonResponse(
            {"error": "Premium required"},
            status=403
        )

    if not tool.file:
        raise Http404

    return FileResponse(
        tool.file.open("rb"),
        as_attachment=True,
        filename=tool.file.name.split("/")[-1]
    )    