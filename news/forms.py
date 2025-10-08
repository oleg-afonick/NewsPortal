from django import forms
from django.utils.translation import gettext_lazy as _

from .models import Post


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'text', 'category', 'image']
        labels = {
            'title': _('Title'),
            'text': _('Content'),
        }
        widgets = {
            'text': forms.Textarea(attrs={'class': 'form-textarea', 'rows': 5, 'cols': 38}),
        }
