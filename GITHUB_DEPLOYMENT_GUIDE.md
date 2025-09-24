# Django博客项目GitHub部署指南

本指南将详细介绍如何将您的Django博客项目推送到GitHub仓库，以便进行版本控制和协作开发。

## 前提条件

在开始之前，请确保您已经完成以下准备工作：

1. 安装Git客户端 - [下载Git](https://git-scm.com/downloads)
2. 拥有GitHub账号 - [注册GitHub](https://github.com/join)
3. 确保项目中不包含敏感信息（如数据库密码、密钥等）

## 步骤1：安装并配置Git

### 1.1 安装Git

根据您的操作系统下载并安装Git客户端。安装完成后，可以通过以下命令验证安装是否成功：

```bash
# Windows用户可以在PowerShell中运行
# Mac/Linux用户可以在终端中运行
git --version
```

### 1.2 配置Git用户信息

设置您的用户名和邮箱，这将出现在您的提交记录中：

```bash
git config --global user.name "您的GitHub用户名"
git config --global user.email "您的GitHub邮箱"
```

## 步骤2：准备您的Django项目

### 2.1 创建合理的.gitignore文件

在项目根目录创建一个`.gitignore`文件，用于忽略不需要提交到仓库的文件（如临时文件、敏感信息、依赖包等）。

```bash
# 在PowerShell中创建.gitignore文件
New-Item .gitignore -ItemType File
```

将以下内容添加到`.gitignore`文件中：

```
# Django项目的标准.gitignore文件
*.log
*.pot
*.pyc
__pycache__/
local_settings.py
db.sqlite3
db.sqlite3-journal
media/
staticfiles/
.env
venv/
*.swp
*.swo
.idea/
.vscode/
*.egg-info/
build/
dist/
*.pem
*.key

# 操作系统文件
.DS_Store
Thumbs.db
```

### 2.2 处理敏感信息

检查您的`settings.py`文件，确保其中不包含敏感信息（如数据库密码、SECRET_KEY等）。建议的做法是：

1. 创建一个`local_settings.py`文件，将敏感信息移到该文件中
2. 在`.gitignore`中添加`local_settings.py`
3. 在`settings.py`的末尾添加以下代码：

```python
# 在settings.py末尾添加
try:
    from .local_settings import *
except ImportError:
    pass
```

## 步骤3：初始化Git仓库

在项目根目录打开命令行工具（PowerShell或终端），执行以下命令初始化Git仓库：

```bash
# 切换到项目根目录（如果尚未在该目录）
cd d:\python\myblog

# 初始化Git仓库
git init
```

## 步骤4：添加文件并提交更改

### 4.1 添加所有文件到暂存区

```bash
git add .
```

### 4.2 提交更改

```bash
git commit -m "初始提交：Django博客项目"
```

## 步骤5：在GitHub上创建新仓库

1. 登录您的GitHub账号
2. 点击右上角的"+"图标，选择"New repository"
3. 填写仓库名称（例如：`django-blog`）
4. 选择仓库可见性（公开或私有）
5. **不要**勾选"Initialize this repository with a README"、"Add .gitignore"或"Choose a license"选项
6. 点击"Create repository"按钮

## 步骤6：关联本地仓库与GitHub仓库

在GitHub创建仓库后，页面会显示仓库的URL。复制这个URL，然后执行以下命令：

```bash
git remote add origin https://github.com/您的用户名/仓库名称.git
```

## 步骤7：推送到GitHub

执行以下命令将本地代码推送到GitHub仓库：

```bash
git push -u origin master
```

如果这是您第一次使用Git连接GitHub，系统可能会提示您输入GitHub的用户名和密码。

> **注意**：自2021年8月起，GitHub不再支持使用密码进行认证，您需要使用个人访问令牌（PAT）代替密码。
> 如何创建个人访问令牌：[Creating a personal access token](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/creating-a-personal-access-token)

## 步骤8：验证推送是否成功

打开您的GitHub仓库页面，刷新后您应该能够看到您的Django项目文件已经成功上传。

## 后续建议

1. **创建README.md文件**：添加项目描述、安装指南、使用说明等信息
2. **添加LICENSE文件**：选择适合您项目的开源许可证
3. **设置GitHub Actions**：实现自动化测试和部署
4. **创建分支策略**：为新功能开发和bug修复创建单独的分支

## 常见问题解决

### 问题1：推送时出现权限错误

**解决方案**：
- 确保您使用的是个人访问令牌（PAT）而不是密码
- 确保您的PAT具有正确的权限（至少需要repo权限）

### 问题2：文件过大无法推送

**解决方案**：
- 使用Git Large File Storage (Git LFS)处理大文件
- 检查是否有不应该提交的大文件（如数据库文件、媒体文件等）

### 问题3：推送冲突

**解决方案**：
- 如果GitHub仓库已有内容，先拉取最新更改：`git pull origin master --allow-unrelated-histories`
- 解决冲突后再推送：`git push origin master`

## 相关链接

- [Git官方文档](https://git-scm.com/doc)
- [GitHub帮助中心](https://docs.github.com/)
- [Django官方文档](https://docs.djangoproject.com/)