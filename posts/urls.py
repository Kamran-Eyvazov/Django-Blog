from django.urls import path
from . import views


urlpatterns = [
        path("like/<int:post_id>/", views.like_post, name="like_post"),
        path('favourite/<int:post_id>/', views.add_favourite, name='add_favourite'),  


]