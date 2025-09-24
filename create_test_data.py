#!/usr/bin/env python
import os
import django
import random
from datetime import datetime, timedelta

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myblog.settings')
django.setup()

from django.contrib.auth.models import User
from blog.models import Post, Category

print("开始创建测试数据...")

# 创建测试用户
try:
    user = User.objects.get(username='testuser')
    print("测试用户 'testuser' 已存在")
except User.DoesNotExist:
    user = User.objects.create_user(username='testuser', email='test@example.com', password='testpassword')
    print("已创建测试用户 'testuser'")

# 创建测试分类
categories = ['技术', '生活', '旅行', '美食', '学习', '工作']
created_categories = []

for cat_name in categories:
    try:
        category = Category.objects.get(name=cat_name)
        created_categories.append(category)
    except Category.DoesNotExist:
        category = Category.objects.create(name=cat_name, description=f'{cat_name}相关内容')
        created_categories.append(category)
        print(f"已创建分类: {cat_name}")

# 创建测试文章
titles = [
    'Python入门到精通：从零开始的编程之旅',
    'Django框架开发博客系统的最佳实践',
    '如何提高编程效率：实用工具与技巧分享',
    '数据分析入门：使用Pandas处理数据',
    '前端开发趋势：2024年值得关注的技术',
    '周末游记：探索城市周边的隐秘景点',
    '健康生活方式：每日锻炼与饮食习惯',
    '读书分享：那些改变我思维方式的书籍'
]

contents = [
    '''这是一篇关于Python编程的入门文章。在本文中，我们将介绍Python的基础语法、数据类型、控制结构等内容。通过学习本文，你将能够编写简单的Python程序，并为进一步学习打下坚实的基础。\n\nPython是一种易学易用的编程语言，它具有简洁的语法和强大的功能。无论你是编程新手还是有经验的开发者，Python都能满足你的需求。\n\n让我们开始学习Python吧！''',
    '''在这篇文章中，我们将探讨如何使用Django框架开发一个完整的博客系统。Django是一个高级Python Web框架，它鼓励快速开发和干净、实用的设计。\n\n我们将从项目的初始化开始，逐步构建博客系统的各个组件，包括用户认证、文章管理、评论系统等。通过本文的学习，你将能够掌握Django框架的核心概念和最佳实践。''',
    '''提高编程效率是每个开发者都关心的话题。在本文中，我们将分享一些实用的工具和技巧，帮助你更高效地编写代码。\n\n从代码编辑器的选择到自动化工具的使用，从版本控制系统到调试技巧，我们将涵盖开发过程中的各个方面，帮助你节省时间和精力，提高工作效率。''',
    '''数据分析是当今非常热门的领域，而Pandas是Python中最流行的数据分析库之一。在本文中，我们将介绍Pandas的基础功能，包括数据读取、清洗、转换和分析。\n\n通过学习本文，你将能够使用Pandas处理各种类型的数据，并从中提取有价值的信息。无论你是数据科学家还是对数据分析感兴趣的开发者，本文都能为你提供实用的指导。''',
    '''前端开发领域发展迅速，新技术和框架不断涌现。在本文中，我们将展望2024年前端开发的趋势，探讨值得关注的技术和工具。\n\n从JavaScript的新特性到流行框架的更新，从UI/UX设计趋势到性能优化技术，我们将全面分析前端开发的最新动态，帮助你保持技术敏感度。''',
    '''周末时光宝贵，不妨出去走走，探索城市周边的隐秘景点。在本文中，我将分享一次难忘的周末旅行经历，带你领略城市周边的自然风光和人文景观。\n\n从出发前的准备到旅途中的见闻，从美食推荐到拍照技巧，我将详细记录这次旅行的点点滴滴，希望能给你的周末出行提供一些灵感。''',
    '''健康的生活方式是幸福人生的基础。在本文中，我们将探讨如何建立健康的饮食习惯和锻炼计划，帮助你保持身心健康。\n\n从营养均衡的饮食搭配到适合不同人群的运动方式，从作息时间的调整到压力管理的技巧，我们将提供全面的健康生活指南，助你拥有健康快乐的生活。''',
    '''读书是获取知识、开阔视野的重要途径。在本文中，我将分享几本对我影响深远的书籍，这些书籍改变了我的思维方式和生活态度。\n\n从心理学到哲学，从小说到传记，这些书籍涵盖了不同的领域和风格，但它们都有一个共同点：能够引发思考，带来启示。希望这些书籍也能对你有所帮助。'''
]

tags_list = [
    'Python 编程 入门',
    'Django Web开发 框架',
    '效率工具 编程技巧 开发',
    '数据分析 Pandas Python',
    '前端 趋势 JavaScript',
    '旅行 周末 探索',
    '健康 生活 锻炼',
    '读书 分享 成长'
]

# 创建8篇测试文章
for i in range(8):
    # 随机生成发布日期（过去30天内）
    days_ago = random.randint(1, 30)
    publish_date = datetime.now() - timedelta(days=days_ago)
    
    # 创建文章
    post = Post.objects.create(
        title=titles[i],
        content=contents[i],
        author=user,
        category=random.choice(created_categories),  # 随机选择一个分类
        tags=tags_list[i],
        views=random.randint(10, 500),  # 随机生成浏览量
        likes=random.randint(0, 50),    # 随机生成点赞数
        allow_comments=True
    )
    
    # 设置发布日期
    post.published_date = publish_date
    post.save()
    
    print(f"已创建文章: {titles[i]}")

print("\n测试数据创建完成！")
print("\n你可以使用以下信息登录测试：")
print("用户名: testuser")
print("密码: testpassword")
print("\n登录后，你可以查看博客页面，点击新建按钮发布文章，体验新的UI界面和交互功能。")