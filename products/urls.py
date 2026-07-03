from django.urls import include, path
from . import views
urlpatterns = [
    path('',views.home),
    path('upload/',views.upload),
    path('delete/<id>',views.dele),
    path('edit/<id>',views.edited)
]