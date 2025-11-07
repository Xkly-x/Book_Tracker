from django import forms
from .models import Book, ReadingGoal
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class EmailUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True, label="Электронная почта")

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'genre', 'status', 'rating', 'review', 'cover', 'content']
        labels = {
            'title': 'Название книги',
            'author': 'Автор',
            'genre': 'Жанр',
            'status': 'Статус',
            'rating': 'Оценка (1–10)',
            'review': 'Описание',
            'cover': 'Обложка книги',
            'content': 'Коментарий'
        }
    def clean_rating(self):
        rating = self.cleaned_data.get('rating')
        if rating is not None and (rating < 1 or rating > 10):
            raise forms.ValidationError("Оценка должна быть от 1 до 10.")
        return rating

    def clean_cover(self):
        cover = self.cleaned_data.get('cover')
        if cover and hasattr(cover, 'content_type'):
            if not cover.content_type.startswith('image/'):
                raise forms.ValidationError("Можно загружать только изображения!")
        return cover

class GoalForm(forms.ModelForm):
    class Meta:
        model = ReadingGoal
        fields = ['year', 'target_books']
        labels = {
            'year': 'Год',
            'target_books': 'Цель по книгам',
        }
    def clean_target_books(self):
        target_books = self.cleaned_data.get('target_books')
        if target_books < 0:
            raise forms.ValidationError("Количество книг не может быть отрицательным!")
        return target_books
    def clean_year(self):
        year = self.cleaned_data.get('year')
        if year is None or year < 0:
            raise forms.ValidationError("Год не может быть отрицательным!")
        return year
