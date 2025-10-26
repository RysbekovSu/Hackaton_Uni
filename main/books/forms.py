from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

from django import forms

from .models import User, Rated, Book


class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ["name", "username", "email", "password1", "password2"]

    def __init__(self, *args, **kwargs):
        super(RegisterForm, self).__init__(*args, **kwargs)
        self.fields['name'].widget.attrs.update({
            'class': 'name_input input',
            'placeholder': 'Введите ваше имя'
        })
        self.fields['username'].widget.attrs.update({
            'class': 'username_input input',
            'placeholder': 'Выберите уникальный username'
        })
        self.fields['email'].widget.attrs.update({
            'class': 'email_input input',
            'placeholder': 'Введите ваш email'
        })
        self.fields['password1'].widget.attrs.update({
            'class': 'pass_input input',
            'placeholder': 'Введите пароль'
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'pass_input input',
            'placeholder': 'Подтвердите пароль'
        })
        for field in self.fields.values():
            field.label = ''

class UserLoginForm(AuthenticationForm):
    class Meta:
        model = User
        fields = ["username", "password"]

    def __init__(self, *args, **kwargs):
        super(UserLoginForm, self).__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'placeholder': 'Выберите id'
        })
        self.fields['password'].widget.attrs.update({
            'placeholder': 'Введите пароль'
        })
        for field in self.fields.values():
            field.label = ''

from django import forms

# forms.py
from django import forms
from .models import Rated

from django import forms
from .models import Rated

class RatingForm(forms.ModelForm):
    class Meta:
        model = Rated
        fields = ['rating']

    def __init__(self, *args, **kwargs):
        super(RatingForm, self).__init__(*args, **kwargs)
        self.fields['rating'].widget = forms.NumberInput(attrs={'min': 1, 'max': 10})  # Опционально, установите минимальное и максимальное значение для поля рейтинга
