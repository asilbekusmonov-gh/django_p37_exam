from django.contrib import admin

from apps.models import UserJson, Todos


@admin.register(UserJson)
class UserJsonAdmin(admin.ModelAdmin):
    list_display = 'name', 'username', 'email'


@admin.register(Todos)
class UserJsonAdmin(admin.ModelAdmin):
    list_display = 'title', 'completed',
