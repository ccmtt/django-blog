import os
import sys

# 直接设置Django设置模块
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ['DJANGO_SETTINGS_MODULE'] = 'myblog.settings'

# 导入必要的模块
import django
django.setup()

# 直接打印settings模块中的DATABASES配置
from myblog import settings
print("settings.DATABASES配置:")
print(settings.DATABASES)

# 尝试连接数据库
print("\n尝试连接数据库...")
try:
    from django.db import connection
    with connection.cursor() as cursor:
        cursor.execute("SELECT 1")
        result = cursor.fetchone()
        print(f"连接成功！查询结果: {result}")
        print(f"数据库引擎: {connection.vendor}")
        print(f"数据库名称: {connection.settings_dict['NAME']}")
except Exception as e:
    print(f"连接失败: {str(e)}")