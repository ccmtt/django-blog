#!/bin/bash

# 将Django博客项目推送到GitHub仓库的步骤指南

# 步骤1: 初始化Git仓库（如果尚未初始化）
echo "步骤1: 初始化Git仓库（如果尚未初始化）"
git init

# 步骤2: 创建合理的.gitignore文件
if [ ! -f .gitignore ]; then
echo "步骤2: 创建.gitignore文件"
echo "# Django项目的标准.gitignore文件">>.gitignore
echo "*.log">>.gitignore
echo "*.pot">>.gitignore
echo "*.pyc">>.gitignore
echo "__pycache__/">>.gitignore
echo "local_settings.py">>.gitignore
echo "db.sqlite3">>.gitignore
echo "db.sqlite3-journal">>.gitignore
echo "media/">>.gitignore
echo "staticfiles/">>.gitignore
echo ".env">>.gitignore
echo "venv/">>.gitignore
echo "*.swp">>.gitignore
echo "*.swo">>.gitignore
echo ".idea/">>.gitignore
echo ".vscode/">>.gitignore
echo "*.egg-info/">>.gitignore
echo "build/">>.gitignore
echo "dist/">>.gitignore
echo "__pycache__/">>.gitignore
echo "*.pem">>.gitignore
echo "*.key">>.gitignore
echo "# 操作系统文件">>.gitignore
echo ".DS_Store">>.gitignore
echo "Thumbs.db">>.gitignore
fi

# 步骤3: 检查是否有敏感信息需要移除
# 提醒用户检查settings.py中的敏感信息
echo "\n步骤3: 请确保settings.py中没有敏感信息！"
echo "建议：将数据库密码、SECRET_KEY等敏感信息移至环境变量或local_settings.py"
echo "按Enter键继续..."
read

# 步骤4: 添加所有文件到暂存区
echo "\n步骤4: 添加所有文件到暂存区"
git add .

# 步骤5: 提交更改
echo "\n步骤5: 提交更改"
echo "请输入提交消息:"
read commit_message
git commit -m "$commit_message"

# 步骤6: 在GitHub上创建仓库
# 注意：这里需要用户手动在GitHub上创建一个新仓库
echo "\n步骤6: 在GitHub上创建仓库"
echo "请在GitHub上创建一个新的空仓库（不要初始化README、.gitignore或许可证）"
echo "创建完成后，复制仓库URL，然后按Enter键继续..."
read

echo "请输入GitHub仓库URL:"
read repo_url

# 步骤7: 添加远程仓库
echo "\n步骤7: 添加远程仓库"
git remote add origin "$repo_url"

# 步骤8: 推送到GitHub
echo "\n步骤8: 推送到GitHub"
git push -u origin master

echo "\n恭喜！项目已成功推送到GitHub仓库！"
echo "\n下一步建议："
echo "1. 在GitHub上启用Actions进行CI/CD"
echo "2. 添加README.md文件介绍项目"
echo "3. 考虑添加LICENSE文件"