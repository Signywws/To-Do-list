from django.contrib import admin
from .models import Category, Tag, Task

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['title', 'description', 'created_at', 'completion_at', 'category', 'status', 'display_tags']
    search_fields = ['title', 'description']
    list_filter=['created_at', 'completion_at', 'category', 'status', 'tag']
    ordering = ['-created_at']
    readonly_fields = ['created_at']

    # Получаем список тегов у конкретной модели Task

    def display_tags(self, obj):
        tags = obj.tag.all()
        if tags:
            return ', '.join([tag.name for tag in tags[:3]])
        else: 
            return "Нет тегов"
    display_tags.short_description = 'Теги'

