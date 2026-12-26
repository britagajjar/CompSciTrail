from django.core.management.base import BaseCommand
from django.utils.text import slugify

from apps.curriculum.models import Category, Topic
from apps.resources.models import Resource

TRACKS = {
    "Python Programming": ("Start coding with a readable, friendly language.", [
        ("Variables and Data Types", "Store and describe information.",
         "A variable is a name for a value.\n\nage = 21\nname = 'Asha'\n\nCommon types: int, float, str, bool."),
        ("Loops and Conditions", "Make decisions and repeat work.",
         "Use if to choose and for to repeat.\n\nfor n in range(5):\n    if n % 2 == 0:\n        print(n)"),
    ]),
    "Data Structures": ("Organise data so programs stay fast.", [
        ("Arrays and Lists", "Ordered collections with index access.",
         "Reading by index is O(1). Inserting at the front is O(n)."),
        ("Stacks and Queues", "Two simple rules for ordering work.",
         "A stack is last in, first out. A queue is first in, first out."),
    ]),
    "Web Development": ("Build pages and the servers behind them.", [
        ("HTML and CSS Basics", "Structure a page, then style it.",
         "HTML describes content. CSS controls how it looks."),
        ("Django Introduction", "Models, views and templates.",
         "A URL points to a view, the view reads models and renders a template."),
    ]),
}

RESOURCES = [
    ("The Python Tutorial", "https://docs.python.org/3/tutorial/",
     "Official Python tutorial covering loops, functions and classes."),
    ("Django Documentation", "https://docs.djangoproject.com/",
     "Official guide to the Django web framework, models and templates."),
    ("MDN Web Docs", "https://developer.mozilla.org/",
     "Reference for HTML, CSS and JavaScript."),
]


class Command(BaseCommand):
    help = "Load sample tracks, topics and resources"

    def handle(self, *args, **options):
        for name, (description, topics) in TRACKS.items():
            category, _ = Category.objects.get_or_create(
                slug=slugify(name), defaults={"name": name, "description": description})
            for order, (title, summary, content) in enumerate(topics, 1):
                Topic.objects.get_or_create(slug=slugify(title), defaults={
                    "category": category, "title": title, "summary": summary,
                    "content": content, "order": order})
        for title, url, description in RESOURCES:
            resource, created = Resource.objects.get_or_create(
                url=url, defaults={"title": title, "description": description, "is_approved": True})
            if created:
                resource.auto_tag()
        self.stdout.write(self.style.SUCCESS("Sample data loaded."))
