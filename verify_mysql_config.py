import os
import django
from django.conf import settings

# 设置Django设置模块
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myblog.settings')
django.setup()

# 打印加载的数据库配置
print('===== 验证Django数据库配置 =====')
print('数据库引擎: ' + settings.DATABASES['default']['ENGINE'])
print('数据库名称: ' + settings.DATABASES['default']['NAME'])
print('数据库用户: ' + settings.DATABASES['default']['USER'])
print('数据库主机: ' + settings.DATABASES['default']['HOST'])
print('数据库端口: ' + settings.DATABASES['default']['PORT'])

# 检查是否成功加载MySQL配置
if settings.DATABASES['default']['ENGINE'] == 'django.db.backends.mysql':
    print('✓ 成功！Django已加载MySQL配置')
else:
    print('✗ 失败！Django仍加载的是SQLite配置')
