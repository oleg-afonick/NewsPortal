from django.contrib import admin
from modeltranslation.admin import TranslationAdmin

from news.models import Post, Category

class PostAdmin(TranslationAdmin):
    model = Post

class CategoryAdmin(TranslationAdmin):
    model = Category

admin.site.register(Post)
admin.site.register(Category)
