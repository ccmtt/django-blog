#!/usr/bin/env python
import os
import django

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myblog.settings')
django.setup()

from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password

print("开始创建管理员用户...")

# 用户名和密码
username = 'cmt'
password = 'cmt2002121'
email = 'cmt@example.com'

try:
    # 检查用户是否已存在
    user = User.objects.get(username=username)
    print(f"用户 '{username}' 已存在。")
    
    # 更新密码（如果用户已存在）
    user.set_password(password)
    user.is_superuser = True
    user.is_staff = True
    user.save()
    print(f"已更新用户 '{username}' 的密码和权限。")
except User.DoesNotExist:
    # 创建超级用户
    user = User.objects.create_superuser(
        username=username,
        email=email,
        password=password
    )
    print(f"已成功创建管理员用户 '{username}'。")

print("\n管理员用户信息：")
print(f"用户名: {username}")
print(f"密码: {password}")
print("\n您可以使用这些凭据登录Django管理后台和博客系统。")