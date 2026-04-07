from django.contrib import admin
from django.urls import path

from apps.views import TodoPage, TodoDetailView, TodoDelete

urlpatterns = [
    path("admin/", admin.site.urls),
    path('todo', TodoPage.as_view(), name='todo_page'),
    path('todo-detail/<int:pk>', TodoDetailView.as_view(), name='todo_detail'),
    path('todo-delete/<int:pk>', TodoDelete.as_view(), name='todo_delete'),

]
