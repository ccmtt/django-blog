import os
import sys
import django
from django.conf import settings
import pymysql

print("===== Django 数据库配置诊断工具 =====")
print(f"当前工作目录: {os.getcwd()}")

# 1. 检查Python版本和Django版本
print(f"\nPython版本: {sys.version}")
print(f"Django版本: {django.get_version()}")

# 2. 检查PyMySQL是否安装
pymysql_installed = False
try:
    import pymysql
    pymysql_installed = True
    print(f"PyMySQL已安装，版本: {pymysql.__version__}")

except ImportError:
    print("错误: PyMySQL未安装！")

# 3. 检查Django设置模块
print(f"\n当前设置模块: {os.environ.get('DJANGO_SETTINGS_MODULE', '未设置')}")

# 4. 显式设置Django设置并加载
print("\n尝试显式设置并加载Django设置...")
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myblog.settings')
django.setup()

# 5. 检查加载的数据库配置
print("\nDjango实际加载的数据库配置:")
print(f"数据库引擎: {settings.DATABASES['default']['ENGINE']}")
print(f"数据库名称: {settings.DATABASES['default']['NAME']}")
print(f"数据库用户: {settings.DATABASES['default']['USER']}")
print(f"数据库主机: {settings.DATABASES['default']['HOST']}")
print(f"数据库端口: {settings.DATABASES['default']['PORT']}")

# 6. 测试直接连接MySQL
print("\n尝试直接连接MySQL数据库...")
if pymysql_installed:
    try:
        # 使用settings.py中的MySQL配置
        conn = pymysql.connect(
            host=settings.DATABASES['default']['HOST'],
            user=settings.DATABASES['default']['USER'],
            password=settings.DATABASES['default']['PASSWORD'],
            database=settings.DATABASES['default']['NAME'],
            port=int(settings.DATABASES['default']['PORT'])
        )
        print("成功连接到MySQL数据库！")
        
        # 检查数据库中是否有表
        with conn.cursor() as cursor:
            cursor.execute("SHOW TABLES;")
            tables = cursor.fetchall()
            if tables:
                print(f"数据库中存在的表: {[table[0] for table in tables]}")
            else:
                print("警告: 数据库中没有找到任何表！")
        
        conn.close()
        
    except pymysql.MySQLError as e:
        print(f"MySQL连接失败: {e}")
        if e.args[0] == 1049:  # 未知数据库
            print("提示: 请先创建数据库 'mysqlblog'")
            print("创建命令: mysql -u root -p -e \"CREATE DATABASE mysqlblog CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;\"")
        elif e.args[0] == 1045:  # 访问被拒绝
            print("提示: 用户名或密码错误，请检查settings.py中的配置")
        elif e.args[0] == 2003:  # 无法连接到服务器
            print("提示: 无法连接到MySQL服务器，请确保MySQL服务正在运行")
else:
    print("无法测试MySQL连接，因为PyMySQL未安装")

# 7. 检查settings.py文件的实际路径
print("\nsettings.py文件路径检查:")
print(f"settings模块文件路径: {settings.__file__}")
print(f"当前settings.py内容是否与DATABASES配置一致: {settings.DATABASES['default']['ENGINE'] == 'django.db.backends.mysql'}")

# 8. 检查SQLite数据库是否存在
print("\nSQLite数据库检查:")
sqlite_path = os.path.join(settings.BASE_DIR, 'db.sqlite3')
if os.path.exists(sqlite_path):
    print(f"SQLite数据库文件存在: {sqlite_path}")
    print(f"SQLite数据库大小: {os.path.getsize(sqlite_path)} 字节")
else:
    print("SQLite数据库文件不存在")

# 9. 显示可能的解决方案
print("\n===== 可能的解决方案 =====")
if settings.DATABASES['default']['ENGINE'] != 'django.db.backends.mysql':
    print("1. 问题: Django没有加载到正确的MySQL配置")
    print("   解决方案: 确保DJANGO_SETTINGS_MODULE环境变量正确设置，或重启IDE/终端")
elif not pymysql_installed:
    print("1. 问题: 缺少PyMySQL库")
    print("   解决方案: 运行 'pip install pymysql'")
else:
    print("1. 问题: MySQL数据库可能未创建或权限不正确")
    print("   解决方案: 先创建数据库，然后重新运行migrate命令")
    
print("\n完整解决步骤建议:")
print("1. 确保MySQL服务正在运行")
print("2. 创建MySQL数据库: mysql -u root -p -e \"CREATE DATABASE mysqlblog CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;\"")
print("3. 安装PyMySQL: pip install pymysql")
print("4. 在myblog/__init__.py中添加:")
print("   import pymysql")
print("   pymysql.install_as_MySQLdb()")
print("5. 重新运行迁移命令: python manage.py migrate")
print("6. 检查MySQL数据库中的表: mysql -u root -p mysqlblog -e \"SHOW TABLES;\"")