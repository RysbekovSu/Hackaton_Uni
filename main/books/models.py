from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    user_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50, unique=True)
    username = models.CharField(max_length=50, unique=True)
    email = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=100)
    def __str__(self):
        return self.username
    #
    # def get_absolute_url(self):
    #     return reverse('projects', args=[self.id])

    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'User'



class Author(models.Model):
    author_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50, unique=True)
    def __str__(self):
        return self.name
    #
    # def get_absolute_url(self):
    #     return reverse('projects', args=[self.id])



class Tag(models.Model):
    tag_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50, unique=True)
    def __str__(self):
        return self.name
class Genre(models.Model):
    genre_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50, unique=True)
    def __str__(self):
        return self.name
class Recommendation(models.Model):
    recommendation_id = models.AutoField(primary_key=True)
    user_id = models.ForeignKey(User, on_delete=models.CASCADE)
    genre_id = models.ForeignKey(Genre, on_delete=models.CASCADE)
    rate = models.FloatField(null=True, blank=True)
    def __str__(self):
        return f'{self.user_id}+{self.genre_id}'

    class Meta:
        unique_together = ('user_id', 'genre_id')

class Book(models.Model):
    book_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50, unique=True)
    cover = models.ImageField()
    rating = models.IntegerField(null=True, blank=True)
    chapter_amount = models.IntegerField(null=True, blank=True)
    tags = models.ManyToManyField(Tag)
    author_id = models.ForeignKey(Author, on_delete=models.CASCADE)
    lang = models.CharField(max_length=50)
    age = models.CharField(max_length=50)
    year = models.CharField(max_length=50)
    publisher = models.CharField(max_length=50)
    genre_id = models.ManyToManyField(Genre)
    class Meta:
        unique_together = ('name', 'author_id')
    def __str__(self):
        return self.name

class Rated(models.Model):
    rated_id = models.AutoField(primary_key=True)
    user_id = models.ForeignKey(User, on_delete=models.CASCADE)
    book_id = models.ForeignKey(Book, on_delete=models.CASCADE)
    rating = models.IntegerField()

    class Meta:
        unique_together = ('user_id', 'book_id')
    def __str__(self):
        return f'{self.user_id}+{self.book_id}+{self.rating}'

class Chapter(models.Model):
    chapter_id = models.AutoField(primary_key=True)
    book_id = models.ForeignKey(Book, on_delete=models.CASCADE)
    number = models.IntegerField(unique=True)
    name = models.CharField(max_length=50)
    text = models.TextField()
    date = models.DateField()
    class Meta:
        unique_together = ('number', 'book_id')
    def __str__(self):
        return self.name

class ChaptersRead(models.Model):
    chapters_read_id = models.AutoField(primary_key=True)
    user_id = models.ForeignKey(User, on_delete=models.CASCADE)
    book_id = models.ForeignKey(Book, on_delete=models.CASCADE)
    count = models.IntegerField(null=True, blank=True)
    class Meta:
        unique_together = ('user_id', 'book_id')
    def __str__(self):
        return f'{self.user_id}+{self.book_id}+{self.count}'

class IsRead(models.Model):
    is_read_id = models.AutoField(primary_key=True)
    user_id = models.ForeignKey(User, on_delete=models.CASCADE)
    chapter_id = models.ForeignKey(Chapter, on_delete=models.CASCADE)
    class Meta:
        unique_together = ('user_id', 'chapter_id')
    def __str__(self):
        return f'{self.user_id}+{self.chapter_id}'
