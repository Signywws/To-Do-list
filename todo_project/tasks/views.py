from django.shortcuts import render
from .models import Task, Tag, Category
from django.db.models import Q

# Create your views here.
def task_list(request):
    search_query = request.GET.get('q', '').strip()
    tasks = Task.objects.all()
    if search_query:
        tasks = tasks.filter(
            Q(title__icontains=search_query) | 
            Q(description__icontains=search_query)
        )
    context = {
        'tasks' : tasks,
        'search_query' : search_query,
    }
    return render(request, 'index.html', context)

    