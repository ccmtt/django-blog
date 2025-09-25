import re

with open('templates/blog/post_detail.html', 'r', encoding='utf-8') as f:
    content = f.read()

js_pattern = r'<script>(.*?)</script>'
js_matches = re.findall(js_pattern, content, re.DOTALL)

print('找到的JavaScript代码块数量:', len(js_matches))

for i, js_code in enumerate(js_matches):
    print(f'代码块 {i+1} 长度: {len(js_code)} 字符')
    
    if 'setupLikeButton' in js_code:
        print('✓ 找到setupLikeButton函数')
    
    if "getElementById('likeBtn')" in js_code:
        print('✓ 找到getElementById(likeBtn)')
    
    if 'addEventListener' in js_code:
        print('✓ 找到addEventListener')
    
    if 'fetch(' in js_code:
        print('✓ 找到fetch调用')
    
    print('---')