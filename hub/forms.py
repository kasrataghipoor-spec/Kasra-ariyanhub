# forms.py
from django import forms
from django.contrib.auth.models import User
from .models import Profile

from .models import UserFile

# forms.py
from django import forms
from .models import UserFile
import os

class FileUploadForm(forms.ModelForm):
    class Meta:
        model = UserFile
        fields = ["file"]

    # ✅ اضافه کردن user به فرم
    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop("user", None)
        super().__init__(*args, **kwargs)

    def clean_file(self):
        file = self.cleaned_data.get("file")
        
        # اگه فایل بود و کاربر مشخص بود
        if file and self.user:
            # چک کردن پریمیوم بودن
            profile = getattr(self.user, "profile", None)
            is_premium = profile.is_premium_active if profile else False

            # اگه پریمیوم نبود، ویدیو رو بلاک کن
            
        
        return file

class FileRenameForm(forms.Form):
    new_name = forms.CharField(max_length=255, label='نام جدید')

class RegisterForm(forms.Form):
    username = forms.CharField(max_length=150)
    last_name = forms.CharField(max_length=150)
    first_name = forms.CharField(max_length=150)
    email = forms.EmailField()
    phone = forms.CharField(max_length=20, required=False)
    image = forms.ImageField(required=False)
    password1 = forms.CharField()
    password2 = forms.CharField()

    def clean_username(self):
        username = self.cleaned_data["username"]
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("این نام کاربری قبلاً گرفته شده.")
        return username

    def clean_email(self):
        email = self.cleaned_data["email"]
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("این ایمیل قبلاً ثبت شده.")
        return email

    def clean(self):
        cleaned = super().clean()
        p1 = cleaned.get("password1")
        p2 = cleaned.get("password2")
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError("رمز عبور و تکرار آن یکسان نیستند.")
        return cleaned


class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField()
    
    
    
    
    
    
    
    
    
    
class EditProfileForm(forms.ModelForm):
    username = forms.CharField(max_length=150)
    email = forms.EmailField()
    first_name = forms.CharField(max_length=150, required=False)
    last_name = forms.CharField(max_length=150, required=False)

    class Meta:
        model = Profile
        fields = ["phone", "image"]

    def __init__(self, *args, user=None, **kwargs):
        self.user = user
        super().__init__(*args, **kwargs)

        if user:
            self.fields["username"].initial = user.username
            self.fields["email"].initial = user.email
            self.fields["first_name"].initial = user.first_name
            self.fields["last_name"].initial = user.last_name

    def clean_username(self):
        username = self.cleaned_data["username"]

        if User.objects.filter(username=username).exclude(
            pk=self.user.pk
        ).exists():
            raise forms.ValidationError("این نام کاربری قبلاً گرفته شده.")

        return username

    def clean_email(self):
        email = self.cleaned_data["email"]

        if User.objects.filter(email=email).exclude(
            pk=self.user.pk
        ).exists():
            raise forms.ValidationError("این ایمیل قبلاً ثبت شده.")

        return email
