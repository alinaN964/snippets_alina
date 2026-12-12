from django.contrib import admin
from .models import Snippet


@admin.register(Snippet)
class SnippetAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'language', 'style', 'linenos', 'owner', 'created')
    list_filter = ('language', 'style', 'linenos', 'owner')
    search_fields = ('title', 'code', 'owner__username')
    readonly_fields = ('highlighted', 'created')
