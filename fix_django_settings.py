import os
import sys
import shutil
from pathlib import Path

print("===== Django MySQL配置修复工具 =====")
print(f"当前工作目录: {os.getcwd()}")

# 1. 检查当前Django项目的目录结构
print("\n项目目录结构检查:")
project_dir = os.getcwd()
settings_file = os.path.join(project_dir, 'myblog', 'settings.py')

if os.path.exists(settings_file):
    print(f"settings.py文件存在: {settings_file}")
    
    # 2. 备份当前settings.py文件
    backup_file = settings_file + '.backup'
    shutil.copy2(settings_file, backup_file)
    print(f"已创建settings.py备份: {backup_file}")
    
    # 3. 检查settings.py文件中的DATABASES配置
    print("\n检查settings.py中的数据库配置...")
    with open(settings_file, 'r', encoding='utf-8') as f:
        content = f.read()
        
    if 'django.db.backends.mysql' in content:
        print("✓ settings.py中已包含MySQL配置")
    else:
        print("✗ settings.py中未找到MySQL配置！")
        
    if 'django.db.backends.sqlite3' in content:
        print("警告: settings.py中仍存在SQLite配置！")
    
    # 4. 创建一个修复后的settings.py文件，确保只有MySQL配置
    print("\n创建修复后的settings.py文件...")
    
    # 读取原始文件内容
    lines = []
    in_database_section = False
    
    with open(settings_file, 'r', encoding='utf-8') as f:
        for line in f:
            if '# Database' in line:
                in_database_section = True
                lines.append(line)
            elif in_database_section and ('}' in line and len(line.strip()) == 1):
                # 跳过原始的DATABASES配置
                in_database_section = False
                # 添加正确的MySQL配置
                lines.append("\n# 正确的MySQL数据库配置\n")
                lines.append("DATABASES = {\n")
                lines.append("    'default': {\n")
                lines.append("        'ENGINE': 'django.db.backends.mysql',\n")
                lines.append("        'NAME': 'mysqlblog',\n")
                lines.append("        'USER': 'root',\n")
                lines.append("        'PASSWORD': '123456',\n")
                lines.append("        'HOST': 'localhost',\n")
                lines.append("        'PORT': '3306',\n")
                lines.append("        'OPTIONS': {\n")
                lines.append("            'charset': 'utf8mb4',\n")
                lines.append("            'init_command': 'SET sql_mode=STRICT_TRANS_TABLES'\n")
                lines.append("        },\n")
                lines.append("    }\n")
                lines.append("}\n")
            elif in_database_section:
                # 跳过原始数据库配置行
                continue
            else:
                lines.append(line)
    
    # 写入修复后的内容
    with open(settings_file, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    
    print("✓ 已成功更新settings.py文件，确保只有MySQL配置")
    
    # 5. 创建或更新myblog/__init__.py文件，添加PyMySQL支持
    init_file = os.path.join(project_dir, 'myblog', '__init__.py')
    
    if os.path.exists(init_file):
        with open(init_file, 'r', encoding='utf-8') as f:
            init_content = f.read()
        
        if 'pymysql.install_as_MySQLdb()' not in init_content:
            with open(init_file, 'a', encoding='utf-8') as f:
                f.write("\n# 添加PyMySQL支持\n")
                f.write("import pymysql\n")
                f.write("pymysql.install_as_MySQLdb()\n")
            print(f"✓ 已更新{init_file}，添加了PyMySQL支持")
        else:
            print(f"✓ {init_file}中已包含PyMySQL支持")
    else:
        with open(init_file, 'w', encoding='utf-8') as f:
            f.write("# 添加PyMySQL支持\n")
            f.write("import pymysql\n")
            f.write("pymysql.install_as_MySQLdb()\n")
        print(f"✓ 已创建{init_file}，添加了PyMySQL支持")
    
    # 6. 创建一个简单的验证脚本，用于检查Django是否正确加载MySQL配置
    verify_script = os.path.join(project_dir, 'verify_mysql_config.py')
    with open(verify_script, 'w', encoding='utf-8') as f:
        f.write("import os\n")
        f.write("import django\n")
        f.write("from django.conf import settings\n")
        f.write("\n")
        f.write("# 设置Django设置模块\n")
        f.write("os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myblog.settings')\n")
        f.write("django.setup()\n")
        f.write("\n")
        f.write("# 打印加载的数据库配置\n")
        f.write("print('===== 验证Django数据库配置 =====')\n")
        f.write("print('数据库引擎: ' + settings.DATABASES['default']['ENGINE'])\n")
        f.write("print('数据库名称: ' + settings.DATABASES['default']['NAME'])\n")
        f.write("print('数据库用户: ' + settings.DATABASES['default']['USER'])\n")
        f.write("print('数据库主机: ' + settings.DATABASES['default']['HOST'])\n")
        f.write("print('数据库端口: ' + settings.DATABASES['default']['PORT'])\n")
        f.write("\n")
        f.write("# 检查是否成功加载MySQL配置\n")
        f.write("if settings.DATABASES['default']['ENGINE'] == 'django.db.backends.mysql':\n")
        f.write("    print('✓ 成功！Django已加载MySQL配置')\n")
        f.write("else:\n")
        f.write("    print('✗ 失败！Django仍加载的是SQLite配置')\n")
    
    print(f"✓ 已创建验证脚本: {verify_script}")
    
else:
    print(f"错误: 找不到settings.py文件: {settings_file}")
    sys.exit(1)

# 7. 提供完整的修复步骤
print("\n===== 完整修复步骤 =====")
print("1. 确保MySQL服务正在运行")
print("   - 可以在Windows服务中检查MySQL服务状态")
print("   - 或使用命令: net start mysql")
print("")
print('2. 首先创建MySQL数据库 "mysqlblog":')
print('   mysql -u root -p -e "CREATE DATABASE mysqlblog CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"')
print("")
print("3. 运行验证脚本来确认Django是否正确加载MySQL配置:")
print("   python verify_mysql_config.py")
print("")
print("4. 如果验证成功，运行数据库迁移命令:")
print("   python manage.py migrate")
print("")
print("5. 创建超级用户(如果需要):")
print("   python manage.py createsuperuser")
print("")
print('6. 验证MySQL数据库中是否已创建表:')
print('   mysql -u root -p mysqlblog -e "SHOW TABLES;"')
print("")
print("如果遇到问题，请检查以下几点:")
print("- MySQL服务是否正在运行")
print("- 用户名和密码是否正确")
print("- 数据库 'mysqlblog' 是否已创建")
print("- PyMySQL是否已正确安装: pip install pymysql")
print("- 重启IDE或终端，确保环境变量正确加载")