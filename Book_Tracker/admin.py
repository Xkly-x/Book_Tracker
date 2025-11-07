from django.contrib import admin
from django.contrib.admin.sites import AdminSite
from django.contrib.auth.models import User, Group
from django.utils.html import format_html
from Book_Tracker.models import Book, ReadingGoal


class CustomAdminSite(AdminSite):
    site_header = "📚 Book Tracker Admin"
    site_title = "Book Tracker | Панель управления"
    index_title = "Добро пожаловать в панель администратора"


admin_site = CustomAdminSite(name='custom_admin')

admin_site.register(User)
admin_site.register(Group)


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('user', 'title', 'author', 'genre', 'status','rating', 'review', 'show_cover')
    search_fields = ('title', 'author')
    list_filter = ('user','status',)
    def show_cover(self, obj):
        if obj.cover:
            return format_html('<img src="{}" style="width:40px; height:60px; object-fit:cover;">', obj.cover.url)
        return "—"


    show_cover.short_description = "Обложка"
admin_site.register(Book, BookAdmin)

@admin.register(ReadingGoal)
class ReadingGoalAdmin(admin.ModelAdmin):
    list_display = ('user', 'year', 'target_books', 'books_read')
    search_fields = ('year', 'target_books', 'user')
admin_site.register(ReadingGoal)

