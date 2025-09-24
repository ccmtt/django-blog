from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('post/<int:pk>/', views.post_detail, name='post_detail'),
    path('post/<int:pk>/like/', views.post_like, name='post_like'),
    path('tag/<str:tag>/', views.post_by_tag, name='post_by_tag'),
    path('about/', views.about, name='about'),
    path('post/new/', views.post_new, name='post_new'),
    path('test-buttons/', views.test_buttons_view, name='test_buttons'),
    path('test-like-api/', views.test_like_api_view, name='test_like_api'),
    path('test-minimal-like/', views.test_minimal_like_view, name='test_minimal_like'),
    path('test-direct-like-api/', views.test_direct_like_api_view, name='test_direct_like_api'),
]