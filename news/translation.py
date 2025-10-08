from modeltranslation.translator import register, TranslationOptions

from news.models import Post, Category

@register(Post)
class PostTranslationOptions(TranslationOptions):
    fields = ('title', 'text')

@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('name',)