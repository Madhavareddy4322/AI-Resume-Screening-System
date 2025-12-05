# screening/templatetags/form_extras.py
from django import template

register = template.Library()

@register.filter(name='add_class')
def add_class(field, css_class):
    """
    Add a CSS class to a form field widget.
    Usage: {{ form.field|add_class:"form-control" }}
    """
    attrs = field.field.widget.attrs.copy()
    existing = attrs.get("class", "")
    if existing:
        attrs["class"] = existing + " " + css_class
    else:
        attrs["class"] = css_class
    return field.as_widget(attrs=attrs)
