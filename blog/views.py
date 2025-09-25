from django.shortcuts import render, get_object_or_404
from .models import Post, UserProfile
from django.utils import timezone
from django.shortcuts import redirect, get_object_or_404, render
from datetime import datetime
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from .forms import PostForm
from django.views.decorators.csrf import csrf_exempt

# 测试页面视图
def test_buttons_view(request):
    return render(request, 'test_buttons.html')


def test_like_api_view(request):
    return render(request, 'blog/test_like_api.html', {})

# 极简点赞测试页面视图
def test_minimal_like_view(request):
    return render(request, 'test_minimal_like.html', {})

def test_direct_like_api_view(request):
    """测试直接调用点赞API的视图"""
    return render(request, 'test_direct_request.html')

def test_debug_like_view(request):
    """点赞功能调试页面视图"""
    return render(request, 'blog/test_debug_like.html')

def simple_like_test_view(request):
    return render(request, 'blog/simple_like_test.html')

def debug_like_view(request):
    return render(request, 'blog/debug_like.html')

def simple_post_detail_view(request):
    return render(request, 'blog/simple_post_detail.html')

def test_main_like_view(request):
    return render(request, 'blog/test_main_like.html')

def debug_console_view(request):
    return render(request, 'blog/debug_console.html')

def init_debug_view(request):
    return render(request, 'blog/init_debug.html')

def test_main_function_view(request):
    return render(request, 'blog/test_main_function.html')

def test_share_url_view(request):
    return render(request, 'blog/test_share_url.html')

def verify_share_function_view(request):
    return render(request, 'blog/verify_share_function.html')


# 首页视图：显示所有已发布的文章
def post_list(request):
    posts = Post.objects.filter(published_date__lte=datetime.now()).order_by('-published_date')
    return render(request, 'blog/post_list.html', {'posts': posts})

# 文章详情页视图
def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'blog/post_detail.html', {'post': post})

# 按标签筛选文章
def post_by_tag(request, tag):
    posts = Post.objects.filter(tags__contains=tag, published_date__lte=datetime.now()).order_by('-published_date')
    return render(request, 'blog/post_list.html', {'posts': posts, 'tag': tag})

# 关于页面视图
def about(request):
    return render(request, 'blog/about.html')

# 点赞功能视图
@csrf_exempt
def post_like(request, pk):
    if request.method == 'POST':
        try:
            post = Post.objects.get(pk=pk)
            post.likes += 1
            post.save()
            return JsonResponse({'success': True, 'likes': post.likes})
        except Post.DoesNotExist:
            return JsonResponse({'success': False, 'error': '文章不存在'})
    else:
        return JsonResponse({'success': False, 'error': '不支持的请求方法'})

# 创建新文章视图
@login_required
def post_new(request):
    from .models import Category
    
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            
            # 处理分类
            category_id = request.POST.get('category')
            if category_id:
                try:
                    category = Category.objects.get(id=category_id)
                    post.category = category
                except Category.DoesNotExist:
                    pass
            
            # 处理发布设置
            publish_status = request.POST.get('publish_status', 'publish')
            if publish_status == 'publish' or 'save_draft' in request.POST:
                if publish_status == 'publish':
                    # 立即发布
                    publish_date_str = request.POST.get('publish_date')
                    if publish_date_str:
                        try:
                            publish_date = datetime.strptime(publish_date_str, '%Y-%m-%dT%H:%M')
                            post.published_date = publish_date
                        except ValueError:
                            post.publish()
                    else:
                        post.publish()
                else:
                    # 保存草稿
                    post.published_date = None
                
                # 处理评论设置
                allow_comments = request.POST.get('allow_comments') == 'on'
                post.allow_comments = allow_comments
                
                post.save()
                
                if publish_status == 'publish':
                    return redirect('post_detail', pk=post.pk)
                else:
                    # 如果是保存草稿，显示成功消息
                    from django.contrib import messages
                    messages.success(request, '草稿保存成功！')
                    return redirect('post_new')
    else:
        form = PostForm()
        
    # 获取所有分类用于下拉选择
    categories = Category.objects.all()
    
    return render(request, 'blog/publish_post.html', {'form': form, 'categories': categories})

# 用户资料管理视图
@login_required
def profile_view(request):
    from django.contrib.auth.models import User
    
    try:
        user_profile = request.user.userprofile
    except UserProfile.DoesNotExist:
        # 如果用户资料不存在，创建一个新的
        user_profile = UserProfile.objects.create(user=request.user)
    
    if request.method == 'POST':
        # 处理头像上传
        if 'avatar' in request.FILES:
            user_profile.avatar = request.FILES['avatar']
        
        # 处理个人简介
        bio = request.POST.get('bio', '')
        user_profile.bio = bio
        
        user_profile.save()
        
        from django.contrib import messages
        messages.success(request, '个人资料更新成功！')
        return redirect('profile')
    
    return render(request, 'blog/profile.html', {'user_profile': user_profile})
