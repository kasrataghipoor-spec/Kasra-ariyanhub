from django.urls import path
from . import views

app_name = "hub"

urlpatterns = [
    path("", views.hub, name="hub"),
    path("files/", views.file_list, name="file_list"),
    path("tools/", views.tools_page, name="tools"),
    path("about/", views.about_page, name="about"),
    path("register/", views.Register, name="register"),
    path("login/", views.Login, name="login"),
    path("edit-profile/", views.EditProfile, name="edit_profile"),
    path("logout/", views.Logout, name="logout"),
    path("api/hub-data/", views.hub_data_api, name="hub_data_api"),

    # ===== مسیرهای فایل =====
    path("api/files/", views.api_file_list, name="api_file_list"),
    path("api/files/upload/", views.api_file_upload, name="api_file_upload"),
    path("api/files/<int:pk>/delete/", views.api_file_delete, name="api_file_delete"),
    path("api/files/<int:pk>/rename/", views.api_file_rename, name="api_file_rename"),
    path("api/files/<int:pk>/download/", views.api_file_download, name="api_file_download"),

    # ===== مسیرهای لینک عمومی (جدید) =====
    path("api/files/<int:pk>/set-public/", views.set_public_link, name="set_public_link"),
    path("public/<str:slug>/", views.public_download_page, name="public_download_page"),
    path("public/<str:slug>/download/", views.public_download_file, name="public_download_file"),
    
    # ===== مسیرهای ابزارهای پریمیوم =====
    path(
    "api/premium-tools/",
    views.premium_tools_api,
    name="premium_tools_api"
),

path(
    "premium-tools/download/<slug:slug>/",
    views.download_premium_tool,
    name="download_premium_tool"
),
]