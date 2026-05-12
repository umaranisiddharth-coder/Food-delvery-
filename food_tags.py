from django import template

register = template.Library()


@register.filter
def img_src(image_field):
    """
    Returns the correct src for an image field.
    - If the value starts with http/https -> already a URL, return as-is
    - Otherwise -> call .url on the FieldFile (uploaded file)
    - If empty -> return empty string
    """
    if not image_field:
        return ''
    val = str(image_field)
    if val.startswith('http://') or val.startswith('https://'):
        return val
    try:
        return image_field.url
    except Exception:
        return ''
