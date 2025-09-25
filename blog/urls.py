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
    path('test-debug-like/', views.test_debug_like_view, name='test_debug_like'),
    path('simple-like-test/', views.simple_like_test_view, name='simple_like_test'),
    path('debug-like/', views.debug_like_view, name='debug_like'),
    path('simple-post/', views.simple_post_detail_view, name='simple_post_detail'),
    path('test-main-like/', views.test_main_like_view, name='test_main_like'),
    path('debug-console/', views.debug_console_view, name='debug_console'),
    path('init-debug/', views.init_debug_view, name='init_debug'),
    path('test-main-function/', views.test_main_function_view, name='test_main_function'),
    path('test-share-url/', views.test_share_url_view, name='test_share_url'),
    path('verify-share-function/', views.verify_share_function_view, name='verify_share_function'),
    path('profile/', views.profile_view, name='profile'),
]