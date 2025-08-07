from django.urls import path
from . import views # Import views to connect routes to view functions

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('todos/', views.todo_index, name='todo-index'),
    path('todos/<int:todo_id>/', views.todo_detail, name='todo-detail')

]
