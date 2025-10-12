"""
URL configuration for RCode project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from mysite import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.register_view, name="register_views"),
    path('login/', views.login_view, name="login_view"),
    path('Home/', views.Home, name="Home"),
    path("logout/",views.logou,name="logout"),
    path("Blog/",views.Blog,name="Blog"),
    path("contactus/", views.contactus, name="contactus"),
    path("AboutUs/",views.AboutUs,name="AboutUs"),
   
]+ static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
