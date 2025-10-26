from django.contrib import admin

from .models import User, Author, Tag, Genre, Recommendation, Book, Chapter, IsRead, ChaptersRead, Rated

# Register your models here.
admin.site.register(User)
admin.site.register(Author)
admin.site.register(Tag)
admin.site.register(Genre)
admin.site.register(Recommendation)
admin.site.register(Book)
admin.site.register(Chapter)
admin.site.register(ChaptersRead)
admin.site.register(IsRead)
admin.site.register(Rated)
