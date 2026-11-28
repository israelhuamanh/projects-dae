"""Team reviews module (Task 4): render user comments using Django Template auto-escaping."""
from django.template import Context, Template

REVIEWS_TEMPLATE = Template(
    "<ul>{% for r in reviews %}<li><b>{{ r.user.username }}</b>: {{ r.comment }}</li>{% endfor %}</ul>"
)


def render_reviews(reviews):
    """Render review list safely with Django's built-in HTML auto-escaping."""
    return REVIEWS_TEMPLATE.render(Context({"reviews": reviews}))
