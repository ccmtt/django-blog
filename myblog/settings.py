import os

# 定义项目的基础目录路径，用于构建其他文件路径（如模板、静态文件等）
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
#用于加密会话、密码重置等安全相关功能的密钥
SECRET_KEY = '6rhj9j7%z8&(l+#!^p8%b!^xvpj@@c@&v^j4%dexnf2m0l$%5z'
#开发模式，提供详细的错误信息（生产环境应设为False）
DEBUG = True
#允许访问的主机名列表（开发环境为空表示允许任何主机）
ALLOWED_HOSTS = []

#列出项目中安装的所有应用，包括Django内置应用和自定义应用
INSTALLED_APPS = [
    'admin_interface',            # Django Admin Interface - Material Design风格
    'colorfield',                 # 颜色选择器字段
    'django.contrib.admin',       # Django管理后台
    'django.contrib.auth',        # 认证系统
    'django.contrib.contenttypes', # 内容类型框架
    'django.contrib.sessions',     # 会话框架
    'django.contrib.messages',     # 消息框架
    'django.contrib.staticfiles',  # 静态文件管理
    'blog',                        # 自定义博客应用
]

# 解决admin_interface与contenttypes的冲突
X_FRAME_OPTIONS = 'SAMEORIGIN'
SILENCED_SYSTEM_CHECKS = ['security.W019']

#中间件配置
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',  # 安全中间件
    'django.contrib.sessions.middleware.SessionMiddleware',  # 会话中间件
    'django.middleware.common.CommonMiddleware',     # 通用中间件
    'django.middleware.csrf.CsrfViewMiddleware',      # CSRF保护中间件
    'django.contrib.auth.middleware.AuthenticationMiddleware',  # 认证中间件
    'django.contrib.messages.middleware.MessageMiddleware',      # 消息中间件
    'django.middleware.clickjacking.XFrameOptionsMiddleware',    # 点击劫持保护
]

#指定项目的根URL配置模块
ROOT_URLCONF = 'myblog.urls'

#配置Django模板系统，包括模板引擎、模板目录和上下文处理器
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'templates')],  # 模板目录
        'APP_DIRS': True,    # 是否在应用目录中查找模板
        'OPTIONS': {
            'context_processors': [  # 上下文处理器
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

#指定项目的WSGI应用对象的路径，用于部署
WSGI_APPLICATION = 'myblog.wsgi.application'

# MySQL数据库配置
# MySQL数据库配置
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',  # 数据库引擎
        'NAME': 'mysqlblog',  # 数据库名称
        'USER': 'root',  # 数据库用户名
        'PASSWORD': '123456',  # 数据库密码
        'HOST': 'localhost',  # 数据库主机
        'PORT': '3306'  # 数据库端口
    }
}
#配置项目的语言、时区、国际化、本地化和时区支持
LANGUAGE_CODE = 'zh-hans'  # 默认语言（中文简体）
TIME_ZONE = 'Asia/Shanghai'  # 时区（亚洲/上海）
USE_I18N = True  # 启用国际化
USE_L10N = True  # 启用本地化
USE_TZ = False  # 暂时禁用时区支持以解决MySQL时区问题

#设置静态文件的URL前缀，用于在模板中引用静态文件
STATIC_URL = '/static/'  # 静态文件URL前缀

# 设置默认的主键字段类型，解决模型警告
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# 媒体文件配置
MEDIA_URL = '/media/'  # 媒体文件URL前缀
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')  # 媒体文件存储路径
