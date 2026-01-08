from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from base_App import views
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path('home/',views.HomeView, name='home'),
    path('about/',views.AboutView, name='about'),
    path('menu/',views.MenuView, name='menu'),
    path('booktable/',views.BookTableView, name='booktable'),
    path('feedback_form/',views.FeedbackView, name='feedback_form'),
    path('auth/login/', views.LoginView,name='login'),
    
]
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
