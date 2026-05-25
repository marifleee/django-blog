from django.urls import path
from .views import BlogListView, debug_posts

urlpatterns = [
    path('', BlogListView.as_view(), name='home'),
    path('debug/', debug_posts, name='debug'),
]