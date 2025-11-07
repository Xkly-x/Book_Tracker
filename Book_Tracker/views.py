from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import EmailUserCreationForm
from django.contrib.auth import login
from .models import Book, ReadingGoal
from .forms import BookForm, GoalForm
import os

# 🔹 Регистрация пользователя
def register(request):
    if request.method == 'POST':
        form = EmailUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = EmailUserCreationForm()
    return render(request, 'register.html', {'form': form})


# 🔹 Главная страница
@login_required
def home(request):
    # сортируем по дате добавления, новые сверху
    books = Book.objects.filter(user=request.user).order_by('-date_added')

    total = books.count()
    finished = books.filter(status='finished').count()
    reading = books.filter(status='reading').count()
    planned = books.filter(status='planned').count()

    # теперь берём все цели, а не только первую
    goals = ReadingGoal.objects.filter(user=request.user).order_by('-year')

    context = {
        'books': books,
        'goals': goals,
        'total': total,
        'finished': finished,
        'reading': reading,
        'planned': planned,
    }
    return render(request, 'home.html', context)


# 🔹 Добавление книги
@login_required
def add_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            book = form.save(commit=False)
            book.user = request.user
            book.save()
            messages.success(request, "Книга успешно добавлена!")
            return redirect('home')
    else:
        form = BookForm()
    return render(request, 'add_book.html', {'form': form})


# 🔹 Добавление цели
@login_required
def add_goal(request):
    if request.method == 'POST':
        form = GoalForm(request.POST)
        if form.is_valid():
            goal = form.save(commit=False)
            goal.user = request.user
            goal.save()
            messages.success(request, "Цель добавлена!")
            return redirect('home')
    else:
        form = GoalForm()
    return render(request, 'add_goal.html', {'form': form})


# 🔹 Редактирование книги (исправлено сохранение обложки)
@login_required
def edit_book(request, book_id):
    book = get_object_or_404(Book, id=book_id, user=request.user)
    old_cover_path = book.cover.path if book.cover else None

    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES, instance=book)
        if form.is_valid():
            # если пользователь загрузил новую обложку
            if 'cover' in request.FILES:
                # удаляем старую обложку, если она есть и отличается
                if old_cover_path and os.path.isfile(old_cover_path):
                    try:
                        os.remove(old_cover_path)
                    except Exception:
                        pass
            form.save()
            messages.success(request, "Книга успешно обновлена!")
            return redirect('home')
    else:
        form = BookForm(instance=book)

    return render(request, 'edit_book.html', {'form': form, 'book': book})


# 🔹 Удаление книги (через POST-запрос)
@login_required
def delete_book(request, book_id):
    book = get_object_or_404(Book, id=book_id, user=request.user)
    if request.method == 'POST':
        book.delete()
        messages.success(request, "Книга удалена.")
        return redirect('home')
    # 🔻 можно убрать отдельную страницу delete_book.html,
    # если удаление идёт через JS-подтверждение
    return redirect('home')

@login_required
def delete_goal(request, goal_id):
    goal = get_object_or_404(ReadingGoal, id=goal_id, user=request.user)
    if request.method == 'POST':
        goal.delete()
        messages.success(request, "Цель удалена.")
        return redirect('home')
    return redirect('home')

@login_required
def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id, user=request.user)
    return render(request, 'book_detail.html', {'book': book})