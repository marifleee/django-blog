from django.views.generic import ListView
from .models import Post
from django.shortcuts import render


class BlogListView(ListView):
    model = Post
    template_name = 'home.html'

class DebugListView(ListView):
    model = Post
    template_name = 'debug_test.html'

def debug_posts(request):
    from .models import Post
    posts = Post.objects.all()
    return render(request, 'debug_posts.html', {'posts': posts})