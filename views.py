from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Post

class PostListView(ListView):
    model = Post
    context_object_name = "posts"

# DetailView example
class PostDetailView(DetailView):
    model = Post
    context_object_name = "post"

# CreateView example
class PostCreateView(CreateView):
    model = Post
    fields = ["subject", "content"]
    success_url = reverse_lazy("blog:post_list")

# UpdateView example
class PostUpdateView(UpdateView):
    model = Post
    fields = ["subject", "content"]
    success_url = reverse_lazy("blog:post_list")

# DeleteView example
class PostDeleteView(DeleteView):
    model = Post
    success_url = reverse_lazy("blog:post_list")
