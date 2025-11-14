from django.contrib import admin
from django.urls import path
from base.views import redirect_url, index

urlpatterns = [
    path('admin/', admin.site.urls),
    path('<str:code>/', redirect_url, name='redirect_url'),
    path('', index, name='index')
]
