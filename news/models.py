from django.contrib.auth.models import User
from django.db import models
from django.urls import reverse_lazy
from django.utils.translation import gettext_lazy as _


class Author(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    rating = models.IntegerField(default=0)

    def __str__(self):
        return self.user.username


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    subscribers = models.ManyToManyField(User, related_name='categories')

    def __str__(self):
        return self.name


class Post(models.Model):
    news = "NW"
    articles = "AR"
    TYPE_CHOICES = ((news, _("News")), (articles, _("Article")))
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    post_type = models.CharField(max_length=100, choices=TYPE_CHOICES, default=news)
    category = models.ManyToManyField(Category, through="PostCategory")
    created_at = models.DateTimeField(auto_now_add=True)
    title = models.CharField(max_length=100)
    text = models.TextField()
    rating = models.IntegerField(default=0)
    image = models.ImageField(upload_to='images/', null=True, blank=True)
    status = models.CharField(
        max_length=100,
        choices=(
            ('pending', _('pending')),
            ('accepted', _('accepted')),
            ('rejected', _('rejected'))
        ),
        default='pending'
    )

    def like(self):
        self.rating += 1
        self.save()

    def dislike(self):
        self.rating -= 1
        self.save()

    def preview(self):
        if len(self.text) <= 124:
            return self.text
        else:
            return self.text[:124] + "..."

    def get_absolute_url(self):
        return reverse_lazy("post_detail", kwargs={"pk": self.pk})


class PostCategory(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)


class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    rating = models.IntegerField(default=0)

    def like(self):
        self.rating += 1
        self.save()

    def dislike(self):
        self.rating -= 1
        self.save()
