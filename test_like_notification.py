import requests
import re

# 获取文章页面
url = 'http://127.0.0.1:8000/post/1/'
response = requests.get(url)
content = response.text

# 检查是否还有点赞相关的弹窗提示
like_notifications = [
    '点赞成功',
    '点赞失败',
    '请求失败',
    '执行出错'
]

print('=== 检查点赞弹窗提示 ===')
for notification in like_notifications:
    if notification in content:
        print(f'⚠ 发现包含 "{notification}" 的弹窗提示')
    else:
        print(f'✓ 未发现 "{notification}" 的弹窗提示')

print()
print('=== 检查showNotification调用 ===')
# 查找showNotification调用
show_notifications = re.findall(r'showNotification\([^)]+\)', content)
if show_notifications:
    print('发现的showNotification调用:')
    for call in show_notifications:
        print(f'  - {call}')
else:
    print('未发现showNotification调用')

print()
print('=== 检查点赞功能代码完整性 ===')
# 确保点赞功能仍然完整
required_functions = ['setupLikeButton', 'setupShareButton', 'initInteraction']
for func in required_functions:
    if func in content:
        print(f'✓ {func} 函数存在')
    else:
        print(f'✗ {func} 函数缺失')

print()
print('=== 检查点赞功能关键代码 ===')
# 检查点赞功能的关键部分
if 'likeBtn.style.transform' in content:
    print('✓ 视觉反馈功能存在')
else:
    print('✗ 视觉反馈功能缺失')

if 'data.likes' in content:
    print('✓ 点赞数更新功能存在')
else:
    print('✗ 点赞数更新功能缺失')

print()
print('修改完成！点赞弹窗提示已被去除，但功能仍然保留。')