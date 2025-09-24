# 这个脚本不依赖Django，直接使用PyMySQL连接MySQL数据库
import pymysql

# 使用您在settings.py中配置的MySQL连接参数
host = 'localhost'
user = 'root'
password = '123456'
database = 'mysqlblog'
port = 3306

print(f"尝试直接连接到MySQL数据库：host={host}, user={user}, database={database}, port={port}")

# 尝试连接MySQL数据库
try:
    # 建立连接
    connection = pymysql.connect(
        host=host,
        user=user,
        password=password,
        database=database,
        port=port,
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )
    
    print("MySQL数据库连接成功！")
    
    # 执行一个简单的查询
    with connection.cursor() as cursor:
        sql = "SELECT 1"
        cursor.execute(sql)
        result = cursor.fetchone()
        print(f"查询结果: {result}")
    
    # 检查数据库中的表（如果有的话）
    with connection.cursor() as cursor:
        sql = "SHOW TABLES"
        cursor.execute(sql)
        tables = cursor.fetchall()
        print(f"数据库中的表: {tables}")
    
    # 关闭连接
    connection.close()
    print("连接已关闭")
    
    print("\n重要发现：这个测试表明MySQL连接本身是正常的。")
    print("问题出在Django设置模块的加载上 - 即使settings.py文件内容显示MySQL配置，")
    print("但Python脚本导入时实际读取的是SQLite配置。")
    
    print("\n建议的解决方案：")
    print("1. 确保您正在编辑正确的settings.py文件")
    print("2. 尝试重新启动您的编辑器或IDE")
    print("3. 考虑备份当前settings.py，然后创建一个全新的settings.py文件")
    print("4. 检查是否存在环境变量DJANGO_SETTINGS_MODULE覆盖了设置")
    
    # 检查环境变量（仅用于调试）
    import os
    django_settings = os.environ.get('DJANGO_SETTINGS_MODULE')
    print(f"\n当前DJANGO_SETTINGS_MODULE环境变量: {django_settings}")
    
except pymysql.MySQLError as e:
    print(f"MySQL连接失败: {str(e)}")
    print("\n可能的原因：")
    print("1. MySQL服务未运行")
    print("2. 用户名或密码错误")
    print("3. 数据库'mysqlblog'不存在")
    print("4. MySQL配置问题")

except Exception as e:
    print(f"发生未知错误: {str(e)}")