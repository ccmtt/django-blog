# 将博客系统从SQLite迁移到MySQL并实现页面添加文章功能

## 当前数据存储位置

目前，您的博客系统使用的是SQLite数据库，数据存储在项目根目录下的`db.sqlite3`文件中。

## 实现方案

### 步骤1：配置MySQL数据库

1. 首先，确保您已经安装了MySQL服务器并创建了一个数据库

2. 修改`myblog/settings.py`文件中的数据库配置：

```python
# 替换原来的SQLite配置
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'your_database_name',  # 您的MySQL数据库名称
        'USER': 'root',  # 您的MySQL用户名
        'PASSWORD': '123456',  # 您的MySQL密码
        'HOST': 'localhost',  # MySQL服务器地址
        'PORT': '3306',  # MySQL端口号
        'OPTIONS': {
            'charset': 'utf8mb4',
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'"
        },
    }
}
```

3. 在`myblog/__init__.py`文件中添加以下代码以确保Django使用PyMySQL连接MySQL：

```python
import pymysql
pymysql.install_as_MySQLdb()
```

### 步骤2：创建数据库迁移

1. 运行以下命令生成数据库迁移文件：

```
python manage.py makemigrations
```

2. 运行以下命令应用数据库迁移：

```
python manage.py migrate
```

### 步骤3：导入现有数据（可选）

如果您想保留现有文章数据，可以使用Django的dumpdata和loaddata命令：

1. 先备份SQLite数据库中的数据：

```
python manage.py dumpdata > data.json
```

2. 配置MySQL后，导入数据：

```
python manage.py loaddata data.json
```

### 步骤4：创建超级用户

运行以下命令创建一个超级用户，用于登录Django管理界面：

```
python manage.py createsuperuser
```

按照提示输入用户名、电子邮件和密码。

### 步骤5：使用Django管理界面添加文章

1. 启动开发服务器：

```
python manage.py runserver
```

2. 打开浏览器，访问`http://127.0.0.1:8000/admin/`

3. 使用您创建的超级用户凭据登录

4. 在管理界面中，您可以：
   - 点击"Posts"添加新文章
   - 点击"Categories"管理文章分类
   - 编辑和删除现有文章

### 步骤6：自定义添加文章页面（可选）

如果您想创建一个自定义的前端文章添加页面，而不使用Django管理界面，可以按照以下步骤操作：

1. 创建一个表单类（在`blog/forms.py`文件中）：

```python
from django import forms
from .models import Post

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ('title', 'content', 'tags')
```

2. 在`blog/views.py`中添加创建文章的视图函数：

```python
from django.shortcuts import redirect
from .forms import PostForm

@login_required
def post_new(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.publish()
            return redirect('post_detail', pk=post.pk)
    else:
        form = PostForm()
    return render(request, 'blog/post_edit.html', {'form': form})
```

3. 在`blog/urls.py`中添加URL路由：

```python
path('post/new/', views.post_new, name='post_new'),
```

4. 创建`templates/blog/post_edit.html`模板文件：

```html
{% extends 'blog/base.html' %}

{% block content %}
    <h2>添加新文章</h2>
    <form method="POST" class="post-form">{% csrf_token %}
        {{ form.as_p }}
        <button type="submit" class="save btn btn-default">保存</button>
    </form>
{% endblock %}
```

## 注意事项

1. 确保MySQL服务正在运行
2. 在生产环境中，请确保MySQL的用户名和密码不会泄露
3. 如果在迁移过程中遇到问题，可以先创建一个测试数据库进行测试
4. 在完成迁移后，记得更新您的备份策略