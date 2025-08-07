from django.db import models
from django.urls import reverse

class Todo(models.Model):
    title = models.CharField(max_length=100)
    deadline = models.DateField('Deadline')
    description = models.TextField(max_length=300)

    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('todo-detail', kwargs={'todo': self.id})