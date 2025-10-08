from django.utils.translation import gettext_lazy as _

def create_or_edit(context, request_path):
    if "create" in request_path:
        title = _("Addition ")
    else:
        title = _("Editing ")

    if "news" in request_path:
        title += _("an news")
    else:
        title += _("an article")

    context['create_or_edit'] = title
    return context

