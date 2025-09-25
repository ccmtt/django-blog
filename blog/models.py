from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
from datetime import datetime

class Post(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique_for_date='published_date')
    content = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)
    published_date = models.DateTimeField(blank=True, null=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.ForeignKey('Category', on_delete=models.SET_NULL, blank=True, null=True)
    views = models.IntegerField(default=0)
    likes = models.IntegerField(default=0)
    tags = models.CharField(max_length=100, blank=True)
    allow_comments = models.BooleanField(default=True)
    featured_image = models.ImageField(upload_to='post_images/', blank=True, null=True, verbose_name='特色图片')

    def publish(self):
        self.published_date = datetime.now()
        self.save()

    def __str__(self):
        return self.title

class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    avatar = models.ImageField(upload_to='user_avatars/', blank=True, null=True, verbose_name='用户头像')
    bio = models.TextField(max_length=500, blank=True, verbose_name='个人简介')

    def __str__(self):
        return f"{self.user.username} 的个人资料"
