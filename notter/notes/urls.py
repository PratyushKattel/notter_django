from django.urls import path
from . import views

urlpatterns = [
    path('register/',views.register_view,name="register"),
    path('',views.login_view,name='login'),
    path('dashboard/',views.dashboard_view,name='dashboard'),
    path('createnote/',views.create_note_view,name='create_note'),
    path('logout/',views.logout_view,name='logout'),
    path('update/<int:pk>/',views.update_note,name='update_note'),
    path('delete/<int:pk>/',views.delete_note,name='delete_note')
]


