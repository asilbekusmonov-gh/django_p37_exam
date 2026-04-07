from django.shortcuts import redirect
from django.views import View
from django.views.generic import ListView, DetailView

from apps.models import Todos


class TodoPage(ListView):
    model = Todos
    template_name = 'apps/todos.html'
    context_object_name = 'todos'

    def get_queryset(self):
        qs = super().get_queryset()
        _search = self.request.GET.get('search')
        if _search:
            qs = qs.filter(title__icontains=_search)

        return qs



class TodoDetailView(DetailView):
    model = Todos
    template_name = 'apps/todos-detail.html'



class TodoDelete(View):
    def get(self, request, pk, *args, **kwargs):
        Todos.objects.filter(id=pk).delete()
        return redirect('todos_page')






