from django import template

register = template.Library()

"😐 😊 😒"

@register.filter
def emoji(value):
    if value == 0:
        return "😐"
    elif value > 0:
        return "😊"
    else:
        return "😒"
