from django.contrib import admin

# bookapp/admin.py
from django.contrib import admin
from .models import BookRecord

# Customizing the admin display for BookRecord
class BookRecordAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'isbn', 'published_date', 'genre', 'date_added')
    search_fields = ('title', 'author', 'isbn')
    list_filter = ('genre', 'published_date')
    date_hierarchy = 'published_date'

# Register your models here.
admin.site.register(BookRecord, BookRecordAdmin)

