from fastapi import FastAPI
import os
import django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mysite.settings")
django.setup()

app = FastAPI(title="mysite")



@app.get("/todos")
def get_todos():
    from todo.models import Todo
    from todo.serializers import TodoSerializer
    todos = Todo.objects.all()
    serializer = TodoSerializer(todos, many=True)
    return serializer.data
