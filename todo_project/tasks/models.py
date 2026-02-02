from django.db import models


class Tag(models.Model):
    name = models.CharField(max_length=60, blank=True, unique=True)
    class Meta:
        verbose_name = 'Тег'
        verbose_name_plural = 'Теги'
        db_table = 'Tags'
    def __str__(self):
        return self.name



class Category(models.Model):
    name = models.CharField(max_length=70, unique=True)
    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        db_table = 'Categories'

    def __str__(self):
        return self.name


class Task(models.Model):
    STATUS_CHOICES = [
        ('awaiting', 'ожидает'),
        ('in progress', 'в процессе'),
        ('done', 'выполненно')
    ]
    title = models.CharField(max_length=150)
    description = models.CharField()
    created_at = models.DateTimeField(auto_now_add=True)
    completion_at = models.DateTimeField(null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='awaiting')
    tag = models.ManyToManyField(Tag)
    
    class Meta:
        verbose_name = 'Задача'
        verbose_name_plural = 'Задачи'
        db_table = 'Tasks'

    def __str__(self):
        return self.title
