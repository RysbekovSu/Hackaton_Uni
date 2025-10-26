from django.db.models import Avg
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import User, Genre, Recommendation, Chapter, Book, ChaptersRead, Rated


@receiver(post_save, sender=User)
def create_recommendation_for_new_user(sender, instance, created, **kwargs):
    if created:
        genres = Genre.objects.all()
        for genre in genres:
            Recommendation.objects.create(user_id=instance, genre_id=genre)

@receiver(post_save, sender=Genre)
def create_recommendation_for_new_genre(sender, instance, created, **kwargs):
    if created:
        users = User.objects.all()
        for user in users:
            Recommendation.objects.create(user_id=user, genre_id=instance)
@receiver(post_save, sender=Chapter)
def update_chapter_count(sender, instance, created, **kwargs):
    if created:
        book = instance.book_id
        book.chapter_amount = book.chapter_set.count()
        book.save()
@receiver(post_save, sender=User)
def create_chapters_read_for_new_user(sender, instance, created, **kwargs):
    if created:
        books = Book.objects.all()
        for book in books:
            ChaptersRead.objects.create(user_id=instance, book_id=book, count=0)

@receiver(post_save, sender=Book)
def create_chapters_read_for_new_book(sender, instance, created, **kwargs):
    if created:
        users = User.objects.all()
        for user in users:
            ChaptersRead.objects.create(user_id=user, book_id=instance, count=0)

@receiver([post_save, post_delete], sender=Rated)
def update_book_rating(sender, instance, **kwargs):
    book = instance.book_id
    # Вычисляем средний рейтинг для книги
    average_rating = Rated.objects.filter(book_id=book).aggregate(Avg('rating'))['rating__avg']
    # Обновляем поле рейтинга книги
    book.rating = average_rating
    book.save()


def update_recommendation_rating(sender, instance, created, **kwargs):
    if created:
        # Инкрементируем рейтинг жанра в Recommendation при создании новой записи ChaptersRead
        genre_ratings = Recommendation.objects.filter(user_id=instance.user_id)
        for genre_rating in genre_ratings:
            # Check if the genre of the book matches the genre in Recommendation
            if instance.book_id.genre_id.filter(genre_id=genre_rating.genre_id_id).exists():
                genre_rating.rate += 0.1  # Увеличиваем рейтинг на 0.1 при прочтении каждой главы
                genre_rating.save()  # Сохраняем изменения
