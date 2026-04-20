from django.contrib import admin
from .models import Blog, BlogContent, Category, Item, industry, services, team, team_associates,Career

admin.site.register(team)
admin.site.register(team_associates)
admin.site.register(industry)
admin.site.register(services)
admin.site.register(Career)

class BlogContentInline(admin.TabularInline):
    model = BlogContent
    extra = 1


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ('blog_name', 'user_name', 'date', 'category')
    search_fields = ('blog_name', 'user_name', 'category__name')
    list_filter = ('category', 'date')
    inlines = [BlogContentInline]


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name',)
    list_filter = ('created_at',)
