# Django博客项目开发文档

## 项目概述

这是一个基于Django框架开发的博客系统，提供文章发布、管理、点赞、标签分类等功能。

## 技术栈

- 后端框架：Django 2.0
- 数据库：MySQL 或 SQLite
- 数据库驱动：PyMySQL 1.1.1
- 前端：HTML, CSS, JavaScript

## 项目结构

```
myblog/
├── blog/                   # 博客应用
│   ├── __init__.py
│   ├── admin.py            # 后台管理配置
│   ├── apps.py
│   ├── forms.py            # 表单定义
│   ├── migrations/         # 数据库迁移文件
│   ├── models.py           # 数据模型定义
│   ├── static/             # 静态文件
│   ├── templatetags/
│   ├── tests.py
│   ├── urls.py             # 应用URL配置
│   └── views.py            # 视图函数
├── myblog/                 # 项目配置目录
│   ├── __init__.py
│   ├── settings.py         # 项目设置
│   ├── urls.py             # 项目URL根配置
│   └── wsgi.py
├── templates/              # 模板文件
│   ├── blog/               # 博客应用模板
│   └── test_*.html         # 测试页面模板
├── manage.py               # Django管理脚本
├── requirements.txt        # 项目依赖
└── 其他辅助脚本文件
```

## 数据库设计

### Post模型

| 字段名 | 类型 | 描述 |
|--------|------|------|
| title | CharField(200) | 文章标题 |
| slug | SlugField(200) | URL友好的标识符 |
| content | TextField | 文章内容 |
| created_date | DateTimeField | 创建时间 |
| published_date | DateTimeField | 发布时间 |
| author | ForeignKey(User) | 作者 |
| category | ForeignKey(Category) | 分类 |
| views | IntegerField | 浏览量 |
| likes | IntegerField | 点赞数 |
| tags | CharField(100) | 标签 |
| allow_comments | BooleanField | 是否允许评论 |

### Category模型

| 字段名 | 类型 | 描述 |
|--------|------|------|
| name | CharField(100) | 分类名称 |
| description | TextField | 分类描述 |
| created_date | DateTimeField | 创建时间 |

## 功能模块

### 1. 文章管理

- **创建文章**：登录用户可以创建新文章，设置标题、内容、标签、分类、是否允许评论
- **发布文章**：可以立即发布或保存为草稿
- **文章列表**：首页显示所有已发布的文章，按发布时间倒序排列
- **文章详情**：查看单篇文章的详细内容
- **按标签筛选**：通过标签筛选相关文章

### 2. 互动功能

- **点赞功能**：用户可以对文章进行点赞，点赞数实时更新
- **分享功能**：支持文章分享到社交媒体
- **评论功能**：可配置是否允许对文章进行评论

### 3. 后台管理

- Django自带的管理后台，支持文章、分类的管理
- 支持批量操作、搜索、筛选等功能

## 路由配置

| URL | 视图函数 | 功能 |
|-----|----------|------|
| `/` | post_list | 首页，显示所有已发布文章 |
| `/post/<int:pk>/` | post_detail | 文章详情页 |
| `/post/<int:pk>/like/` | post_like | 文章点赞API |
| `/tag/<str:tag>/` | post_by_tag | 按标签筛选文章 |
| `/about/` | about | 关于页面 |
| `/post/new/` | post_new | 创建新文章 |
| `/test-buttons/` | test_buttons_view | 测试按钮页面 |
| `/test-like-api/` | test_like_api_view | 测试点赞API页面 |
| `/test-minimal-like/` | test_minimal_like_view | 极简点赞测试页面 |
| `/test-direct-like-api/` | test_direct_like_api_view | 测试直接调用点赞API页面 |

## 开发指南

### 环境配置

1. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```

2. 数据库配置：
   - 修改 `myblog/settings.py` 中的数据库设置
   - 默认使用MySQL配置，可以根据需要切换到SQLite

3. 数据库迁移：
   ```bash
   python manage.py migrate
   ```

4. 创建超级用户：
   ```bash
   python manage.py createsuperuser
   ```

5. 运行开发服务器：
   ```bash
   python manage.py runserver
   ```

### 创建测试数据

项目包含 `create_test_data.py` 脚本，可用于创建测试文章数据。

### 文章发布方法

1. 通过管理后台发布：访问 `/admin/` 登录后进行文章管理
2. 通过前台表单发布：登录后访问 `/post/new/` 创建新文章
3. 通过命令行脚本发布：使用 `publish_post.py` 脚本

## 常见问题解决

### 数据库连接问题

如果遇到MySQL连接问题，可以参考以下步骤：

1. 确保MySQL服务正在运行
2. 检查数据库配置是否正确
3. 确保已创建对应的数据库：
   ```bash
   mysql -u root -p -e "CREATE DATABASE mysqlblog CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
   ```
4. 确保已安装PyMySQL库
5. 参考项目中的 `detailed_db_diagnostics.py` 和 `simple_mysql_check.py` 脚本进行诊断

### 功能问题

1. **文章无法在前台显示**：检查文章是否已设置发布日期
2. **点赞功能不工作**：检查JavaScript代码是否正确加载，浏览器控制台是否有错误
3. **URL访问404错误**：确保URL配置正确，文章slug已生成

## 注意事项

1. 项目目前处于开发阶段，DEBUG模式已开启
2. 生产环境需要修改SECRET_KEY和关闭DEBUG模式
3. 项目包含一些测试视图和页面，用于开发调试
4. 数据库配置中的密码以明文形式存储，在生产环境应使用环境变量或其他安全方式管理