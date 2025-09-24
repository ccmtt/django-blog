import os
import sys
import django

# 添加项目目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 设置Django设置模块为我们新创建的设置文件
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myblog.new_settings')

# 尝试初始化Django
print("尝试使用新的设置文件初始化Django...")
try:
    django.setup()
    print("✓ 成功！新的设置文件没有语法错误，Django已成功初始化")
    
    # 导入设置并显示一些信息
    from django.conf import settings
    print(f"\n数据库配置信息:")
    print(f"引擎: {settings.DATABASES['default']['ENGINE']}")
    print(f"数据库名: {settings.DATABASES['default']['NAME']}")
    print(f"用户: {settings.DATABASES['default']['USER']}")
    print(f"主机: {settings.DATABASES['default']['HOST']}")
    print(f"端口: {settings.DATABASES['default']['PORT']}")
    
    # 验证MySQL引擎
    if 'mysql' in settings.DATABASES['default']['ENGINE']:
        print("\nMySQL配置已正确设置")
        print("\n下一步建议:")
        print("1. 确保MySQL服务正在运行")
        print("2. 创建MySQL数据库: mysql -u root -p -e \"CREATE DATABASE mysqlblog CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;\"")
        print("3. 备份原settings.py文件，然后用new_settings.py替换它")
        print("4. 运行 'python manage.py migrate' 来创建数据库表")
    else:
        print("\n警告：数据库引擎不是MySQL")
        
except Exception as e:
    print(f"✗ 失败！初始化Django时出错: {e}")
    import traceback
    traceback.print_exc()