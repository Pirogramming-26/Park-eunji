from django.urls import path

from . import views

urlpatterns = [
    path('devtools/', views.devtool_list, name='devtool_list'),
    path('devtools/create/', views.devtool_create, name='devtool_create'),
    path('devtools/<int:pk>/', views.devtool_detail, name='devtool_detail'),
    path('devtools/<int:pk>/update/', views.devtool_update, name='devtool_update'),
    path('devtools/<int:pk>/delete/', views.devtool_delete, name='devtool_delete'),
]
