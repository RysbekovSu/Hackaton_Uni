from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect

# Create your views here.
from django.shortcuts import render
from django.http import HttpResponse
from django.views.generic import DetailView

from . import models
from .forms import RegisterForm, UserLoginForm, RatingForm
from .models import Book, Chapter, ChaptersRead, Rated, Recommendation

from django.shortcuts import render
from .models import Book, Chapter, IsRead

from django.contrib.auth.decorators import login_required
# В файле views.py

from django.shortcuts import render, redirect, get_object_or_404
from .models import Rated, Book, Chapter, IsRead, ChaptersRead
# views.py

from django.shortcuts import render, redirect
from .models import Rated, Book
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Book, Chapter, Rated, IsRead, ChaptersRead
from django.shortcuts import get_object_or_404
from django.shortcuts import redirect

from django.shortcuts import redirect
from django.shortcuts import redirect
@login_required
def index(request):
    all_books = Book.objects.all()
    books_with_chapters = {}

    for book in all_books:
        chapters = Chapter.objects.filter(book_id=book)
        books_with_chapters[book] = chapters

        if request.user.is_authenticated:
            user = request.user
            for chapter in chapters:
                is_read_exists = IsRead.objects.filter(user_id=user.pk, chapter_id=chapter.pk).exists()
                chapter.is_read = is_read_exists

            chapters_read_count = ChaptersRead.objects.filter(user_id=user, book_id=book).count()
            book.chapters_read_count = chapters_read_count

            chapters_read_count = IsRead.objects.filter(user_id=user.pk, chapter_id__book_id=book.pk).count()
            book.chapters_read = chapters_read_count

            rated_book = Rated.objects.filter(user_id=user, book_id=book).first()
            if rated_book:
                book.my_rating = rated_book.rating
            else:
                book.my_rating = None

            # Создаем форму для текущей книги с уникальным идентификатором
            form = RatingForm(request.POST or None, prefix=f'book_{book.pk}')

            if request.method == 'POST':
                if form.is_valid():
                    # Создаем или обновляем рейтинг книги
                    Rated.objects.update_or_create(
                        user_id=user,
                        book_id=book,
                        defaults={'rating': form.cleaned_data['rating']}
                    )
                    return redirect('/index')  # Перенаправляем пользователя на ту же страницу или куда-то еще

            # Добавляем форму к текущей книге
            book.form = form

    # Передаем книги с главами в контекст шаблона
    return render(request, 'main/index.html', {'books_with_chapters': books_with_chapters})

from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import DetailView
from .models import Chapter, IsRead

from django.shortcuts import get_object_or_404
@login_required
def search(request):
    all_books = Book.objects.all()
    books_with_chapters = {}

    for book in all_books:
        chapters = Chapter.objects.filter(book_id=book)
        books_with_chapters[book] = chapters

        if request.user.is_authenticated:
            user = request.user
            for chapter in chapters:
                is_read_exists = IsRead.objects.filter(user_id=user.pk, chapter_id=chapter.pk).exists()
                chapter.is_read = is_read_exists

            chapters_read_count = ChaptersRead.objects.filter(user_id=user, book_id=book).count()
            book.chapters_read_count = chapters_read_count

            chapters_read_count = IsRead.objects.filter(user_id=user.pk, chapter_id__book_id=book.pk).count()
            book.chapters_read = chapters_read_count

            rated_book = Rated.objects.filter(user_id=user, book_id=book).first()
            if rated_book:
                book.my_rating = rated_book.rating
            else:
                book.my_rating = None

            # Создаем форму для текущей книги с уникальным идентификатором
            form = RatingForm(request.POST or None, prefix=f'book_{book.pk}')

            if request.method == 'POST':
                if form.is_valid():
                    # Создаем или обновляем рейтинг книги
                    Rated.objects.update_or_create(
                        user_id=user,
                        book_id=book,
                        defaults={'rating': form.cleaned_data['rating']}
                    )
                    return redirect('/index')  # Перенаправляем пользователя на ту же страницу или куда-то еще

            # Добавляем форму к текущей книге
            book.form = form

    # Передаем книги с главами в контекст шаблона
    return render(request, 'main/search.html', {'books_with_chapters': books_with_chapters})


class ChapterRead(LoginRequiredMixin, DetailView):
    model = Chapter
    template_name = 'main/chapter.html'
    context_object_name = 'chapter'

    def get(self, request, *args, **kwargs):
        # Получаем текущего пользователя (так как LoginRequiredMixin гарантирует, что пользователь аутентифицирован)
        user = self.request.user
        # Получаем объект главы
        chapter = self.get_object()

        # Проверяем, существует ли запись IsRead для текущего пользователя и главы
        is_read_exists = IsRead.objects.filter(user_id=user.pk, chapter_id=chapter.pk).exists()

        # Если запись не существует, создаем новую и увеличиваем count в записи ChaptersRead
        if not is_read_exists:
            is_read_instance = IsRead.objects.create(user_id=user, chapter_id=chapter)
            # Теперь увеличиваем count на единицу
            chapters_read_instance, created = ChaptersRead.objects.get_or_create(user_id=user, book_id=chapter.book_id)
            if created:
                chapters_read_instance.count = 1
            else:
                chapters_read_instance.count += 1
            chapters_read_instance.save()

        return super().get(request, *args, **kwargs)




def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data["password1"])
            user.save()
            # Перенаправление на главную страницу или другую страницу после успешной регистрации
            return redirect('/index')
    else:
        form = RegisterForm()
    return render(request, 'main/register.html', {'form': form})


# UserLoginForm
def user_login(request):
    if request.method == 'POST':
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('../index')
            else:
                form.add_error(None, "Invalid username or password")
    else:
        form = UserLoginForm()
    return render(request, 'main/login.html', {'form': form})

def user_logout(request):
    logout(request)
    return redirect('/')
