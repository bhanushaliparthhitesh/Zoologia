from django import template
import string

register = template.Library()

@register.simple_tag
def get_alphabet():
    return list(string.ascii_lowercase)
