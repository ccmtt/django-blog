#!/usr/bin/env python
import os
import sys
from datetime import datetime

# 设置Django环境
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myblog.settings')

# 导入Django模块
import django
django.setup()

# 导入博客模型
from blog.models import Post
from django.contrib.auth.models import User

def publish_new_post(title, content, author_username, tags=''):
    """发布新的博客文章"""
    try:
        # 获取作者用户对象
        author = User.objects.get(username=author_username)
        
        # 创建新文章
        post = Post(
            title=title,
            content=content,
            author=author,
            tags=tags,
            published_date=datetime.now()  # 立即发布
        )
        
        # 保存文章（slug会自动生成）
        post.save()
        
        print(f"\n✓ 成功发布文章: {title}")
        print(f"文章ID: {post.id}")
        print(f"发布日期: {post.published_date}")
        print(f"URL Slug: {post.slug}")
        
    except User.DoesNotExist:
        print(f"✗ 错误: 找不到用户 '{author_username}'")
    except Exception as e:
        print(f"✗ 发布文章时出错: {e}")

if __name__ == '__main__':
    if len(sys.argv) < 4:
        print("用法: python publish_post.py '文章标题' '文章内容' '作者用户名' [标签]")
        sys.exit(1)
        
    title = sys.argv[1]
    content = sys.argv[2]
    author_username = sys.argv[3]
    tags = sys.argv[4] if len(sys.argv) > 4 else ''
    
    publish_new_post(title, content, author_username, tags)