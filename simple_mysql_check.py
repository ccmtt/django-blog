import os
import sys

# 确保我们使用正确的设置模块
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myblog.settings')

# 尝试导入Django并检查设置
print("尝试导入Django并检查数据库配置...")
try:
    import django
    from django.conf import settings
    
    print(f"Django版本: {django.get_version()}")
    print(f"设置模块: {settings.SETTINGS_MODULE}")
    
    # 直接打印DATABASES配置
    print("\n数据库配置:")
    print(f"数据库引擎: {settings.DATABASES['default'].get('ENGINE', '未设置')}")
    print(f"数据库名称: {settings.DATABASES['default'].get('NAME', '未设置')}")
    print(f"数据库用户: {settings.DATABASES['default'].get('USER', '未设置')}")
    print(f"数据库主机: {settings.DATABASES['default'].get('HOST', '未设置')}")
    print(f"数据库端口: {settings.DATABASES['default'].get('PORT', '未设置')}")
    
    # 检查是否加载了MySQL配置
    if settings.DATABASES['default'].get('ENGINE', '') == 'django.db.backends.mysql':
        print("\n✓ 成功！Django已加载MySQL配置")
    else:
        print("\n✗ 失败！Django加载的不是MySQL配置")
        print("\n问题分析:")
        print("1. settings.py文件可能存在语法错误")
        print("2. 请尝试重新创建settings.py文件")
        print("3. 或者直接使用以下步骤创建一个新的Django项目:")
        print("   a. django-admin startproject myblog_new")
        print("   b. 复制原来的应用和模板到新项目")
        print("   c. 正确配置MySQL设置")
    
except Exception as e:
    print(f"发生错误: {e}")
    print("\n详细错误信息:")
    import traceback
    traceback.print_exc()
    
    print("\n建议解决方案:")
    print("1. 检查settings.py文件是否存在语法错误")
    print("2. 尝试创建一个全新的Django项目并迁移您的应用")
    print("3. 或者暂时回退到SQLite配置以确保项目可以正常运行")

# 提供创建MySQL数据库的命令
print("\n===== MySQL数据库设置建议 =====")
print("1. 确保MySQL服务正在运行")
print("2. 创建MySQL数据库:")
print('   mysql -u root -p -e "CREATE DATABASE mysqlblog CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"')
print("3. 检查MySQL连接:")
print('   mysql -u root -p mysqlblog -e "SELECT 1;"')