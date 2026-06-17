from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # 👇 এখানে খালি '' এর জায়গায় 'tasks/' লিখে দিন
    path('tasks/', include('tasks.urls')),  
]