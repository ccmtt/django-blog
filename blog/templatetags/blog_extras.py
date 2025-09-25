from django import template
from blog.models import Post
from django.utils import timezone
from datetime import datetime

register = template.Library()

@register.simple_tag
def get_recent_posts(count=5):
    """获取最新的文章"""
    return Post.objects.filter(published_date__lte=datetime.now()).order_by('-published_date')[:count]