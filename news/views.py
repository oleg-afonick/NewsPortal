from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import PermissionRequiredMixin, LoginRequiredMixin
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import DetailView, CreateView, UpdateView, DeleteView, ListView
from django_filters.views import FilterView

from .forms import PostForm
from .models import Post, Category
from .filters import PostFilter
from .utils import create_or_edit


class PostListView(FilterView):
    model = Post
    context_object_name = 'posts'
    template_name = 'news/post_list.html'
    ordering = ('-created_at',)
    paginate_by = 10
    filterset_class = PostFilter


class PostDetailView(DetailView):
    model = Post
    context_object_name = 'post'
    template_name = 'news/post_detail.html'


class PostCreateView(PermissionRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = 'news/post_create_or_update.html'
    permission_required = 'news.add_post'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return create_or_edit(context, self.request.path)

    def form_valid(self, form):
        post = form.save(commit=False)
        post.author = self.request.user.author
        if 'articles' in self.request.path:
            post.post_type = 'AR'
        post.save()
        return super().form_valid(form)


class PostUpdateView(UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'news/post_create_or_update.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        return create_or_edit(context, self.request.path)


class PostDeleteView(DeleteView):
    model = Post
    context_object_name = 'post'
    template_name = 'news/post_delete.html'
    success_url = reverse_lazy("post_list")


class CategoryListView(LoginRequiredMixin, ListView):
    model = Category
    template_name = 'news/category_list.html'
    context_object_name = 'categories'


@login_required
def subscribe(request, pk):
    category = Category.objects.get(pk=pk)
    category.subscribers.add(request.user)
    return redirect(request.META.get('HTTP_REFERER'))


@login_required
def unsubscribe(request, pk):
    category = Category.objects.get(pk=pk)
    category.subscribers.remove(request.user)
    return redirect(request.META.get('HTTP_REFERER'))


def set_tz(request):
    request.session['django_timezone'] = request.POST['timezone']
    return redirect(request.META['HTTP_REFERER'])