from django import forms
from .models import Post

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ('title', 'content', 'tags', 'featured_image')
        widgets = {
            'title': forms.TextInput(attrs={'class': 'w-full px-4 py-3 rounded-lg border-2 border-gray-300 focus:border-primary focus:ring-2 focus:ring-primary/20 transition-all duration-300', 'placeholder': '输入文章标题...'}),
            'content': forms.Textarea(attrs={'class': 'w-full px-4 py-3 rounded-b-lg border-2 border-gray-300 focus:border-primary focus:ring-2 focus:ring-primary/20 transition-all duration-300', 'rows': '10', 'placeholder': '开始编写你的文章...'}),
            'tags': forms.TextInput(attrs={'class': 'w-full px-4 py-3 rounded-lg border-2 border-gray-300 focus:border-primary focus:ring-2 focus:ring-primary/20 transition-all duration-300', 'placeholder': '用空格分隔多个标签，如：技术 编程 分享'}),
            'featured_image': forms.FileInput(attrs={'class': 'w-full px-4 py-3 rounded-lg border-2 border-gray-300 focus:border-primary focus:ring-2 focus:ring-primary/20 transition-all duration-300', 'accept': 'image/*'})
        }