from django.db import models
from django.contrib.auth.models import User
from ckeditor_uploader.fields import RichTextUploadingField
from django.dispatch import receiver
import os


class Book(models.Model):
    STATUS_CHOICES = [
        ('reading', 'Читаю'),
        ('finished', 'Прочитано'),
        ('planned', 'В планах'),
    ]

    GENRE_CHOICES = [
        ('fantasy', 'Фэнтези'),
        ('sci-fi', 'Научная фантастика'),
        ('romance', 'Романтика'),
        ('mystery', 'Детектив'),
        ('horror', 'Ужасы'),
        ('adventure', 'Приключения'),
        ('classic', 'Классика'),
        ('non-fiction', 'Нон-фикшн'),
        ('biography', 'Биография'),
        ('self-help', 'Саморазвитие'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    genre = models.CharField(max_length=50, choices=GENRE_CHOICES, default='fantasy')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='planned')
    rating = models.PositiveIntegerField(null=True, blank=True,)
    review = models.TextField(blank=True)
    date_added = models.DateField(auto_now_add=True)
    content = RichTextUploadingField(config_name='default', default='')
    cover = models.ImageField(upload_to='book_covers/', blank=True, null=True)

    def __str__(self):
        return f"{self.title} ({self.get_status_display()})"


class ReadingGoal(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    year = models.IntegerField()
    target_books = models.IntegerField()
    books_read = models.IntegerField(default=0)

    def __str__(self):
        return f"Цель {self.user.username} — {self.year}"


@receiver(models.signals.pre_save, sender=Book)
def auto_delete_cover_on_change(sender, instance, **kwargs):
    if not instance.pk:
        return False  # новая книга — пропускаем

    try:
        old_cover = Book.objects.get(pk=instance.pk).cover
    except Book.DoesNotExist:
        return False

    new_cover = instance.cover
    if old_cover and old_cover != new_cover and os.path.isfile(old_cover.path):
        os.remove(old_cover.path)


@receiver(models.signals.post_delete, sender=Book)
def auto_delete_cover_on_delete(sender, instance, **kwargs):
    if instance.cover and os.path.isfile(instance.cover.path):
        os.remove(instance.cover.path)
