from django.contrib import admin

from django.urls import path

from django.contrib.auth import views as auth_views

from eventos.views import HomeView, EventoCreateView, EventoUpdateView, EventoDeleteView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('', HomeView.as_view(), name='home'),
    path('evento/nuevo/', EventoCreateView.as_view(), name='evento_nuevo'),
    path('evento/editar/<int:pk>/', EventoUpdateView.as_view(), name='evento_editar'),
    path('evento/eliminar/<int:pk>/', EventoDeleteView.as_view(), name='evento_eliminar'),
]
