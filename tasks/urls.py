from django.urls import path
from . import views

urlpatterns = [
    path('', views.task_list, name='task_list'),                  # 👈 এটি মূল হোমপেজ (http://127.0.0.1:8000/)
    path('create/', views.task_create, name='task_create'),       # 👈 এটি ফর্মের পেজ (http://127.0.0.1:8000/create/)
    path('update/<int:pk>/', views.task_update, name='task_update'),
    path('delete/<int:pk>/', views.task_delete, name='task_delete'),
    path('toggle/<int:pk>/', views.task_toggle, name='task_toggle'),
]