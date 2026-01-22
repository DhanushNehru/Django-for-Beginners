import os
import django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "demo.settings")
django.setup()
from myapp.models import TodoItem

if not TodoItem.objects.exists():
    TodoItem.objects.create(title="Buy Milk", completed=False)
    TodoItem.objects.create(title="Walk the dog", completed=True)
    print("Todo items created.")
else:
    print("Todos already exist.")
