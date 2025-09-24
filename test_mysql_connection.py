import os
import sys
import importlib

# 设置当前工作目录到项目根目录
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# 打印调试信息，检查当前工作目录
print(f"当前工作目录: {os.getcwd()}")
print(f"Python路径: {sys.path}")

# 强制设置Django设置模块环境变量
os.environ['DJANGO_SETTINGS_MODULE'] = 'myblog.settings'
print(f"设置模块: {os.environ.get('DJANGO_SETTINGS_MODULE')}")

# 尝试直接导入settings模块进行调试
print("尝试直接导入settings模块...")
try:
    from myblog import settings
    print(f"settings模块导入成功！")
    print(f"DATABASES配置: {settings.DATABASES}")
except Exception as e:
    print(f"settings模块导入失败: {str(e)}")

# 导入Django并设置
print("导入Django并设置...")
import django
django.setup()

# 重新加载设置模块
print("重新加载settings模块...")
importlib.reload(sys.modules['myblog.settings'])
from myblog import settings
print(f"重新加载后DATABASES配置: {settings.DATABASES}")

# 尝试连接数据库并执行简单查询
try:
    from django.db import connection
    # 执行一个简单的查询来测试连接
    with connection.cursor() as cursor:
        cursor.execute("SELECT 1")
        result = cursor.fetchone()
        print("数据库连接测试成功！")
        print(f"查询结果: {result}")
    
    # 获取数据库引擎信息
    db_engine = connection.vendor
    db_name = connection.settings_dict['NAME']
    print(f"当前使用的数据库引擎: {db_engine}")
    print(f"数据库名称: {db_name}")
    print(f"完整数据库配置: {connection.settings_dict}")
    
    # 如果是MySQL，检查是否有表存在
    if db_engine == 'mysql':
        with connection.cursor() as cursor:
            cursor.execute("SHOW TABLES")
            tables = cursor.fetchall()
            print(f"数据库中的表数量: {len(tables)}")
            print("表列表:")
            for table in tables:
                print(f"- {table[0]}")
                
except Exception as e:
    print(f"MySQL连接测试失败！")
    print(f"错误信息: {str(e)}")
    print("请检查以下几点:")
    print("1. MySQL服务是否正在运行")
    print("2. settings.py中的数据库配置是否正确")
    print("3. 数据库用户是否有足够的权限")
    print("4. PyMySQL是否正确安装")