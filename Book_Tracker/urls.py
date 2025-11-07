from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add_book/', views.add_book, name='add_book'),
    path('add_goal/', views.add_goal, name='add_goal'),
    path('edit_book/<int:book_id>/', views.edit_book, name='edit_book'),
    path('delete_book/<int:book_id>/', views.delete_book, name='delete_book'),
    path('delete_goal/<int:goal_id>/', views.delete_goal, name='delete_goal'),
    path('book/<int:book_id>/', views.book_detail, name='book_detail'),
]
