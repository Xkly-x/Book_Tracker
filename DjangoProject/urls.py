from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from Book_Tracker import views
from Book_Tracker.admin import admin_site

urlpatterns = [
    path('admin/', admin_site.urls),
    path('', include('Book_Tracker.urls')),
    path('ckeditor/', include('ckeditor_uploader.urls')),

    # Вход и выход
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(template_name='registration/logged_out.html'), name='logout'),
    # Регистрация
    path('register/', views.register, name='register'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
