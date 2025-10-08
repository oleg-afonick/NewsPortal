from django_filters import FilterSet, ModelChoiceFilter, CharFilter
from django.utils.translation import gettext_lazy as _

from .models import Author


class PostFilter(FilterSet):
    author = ModelChoiceFilter(queryset=Author.objects.all(), label=_("Author"), empty_label=_("All authors"), )
    title = CharFilter(label=_("Title"), lookup_expr="iregex")
    text = CharFilter(label=_("Content"), lookup_expr="iregex")