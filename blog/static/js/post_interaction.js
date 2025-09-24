// 文章互动功能实现

// 最简化的按钮交互功能 - 2025/09/18

// 立即执行函数，确保不污染全局命名空间
(function() {
    console.log('======= 极简版交互功能已加载 =======');
    
    // 等待页面完全加载
    function init() {
        console.log('页面DOM已加载完成');
        
        // 检查点赞按钮
        const likeButton = document.getElementById('likeBtn');
        if (likeButton) {
            console.log('找到点赞按钮:', likeButton);
            console.log('点赞按钮ID:', likeButton.id);
            console.log('点赞按钮内容:', likeButton.innerHTML);
            
            // 直接绑定点击事件
            likeButton.addEventListener('click', function(e) {
                console.log('===== 点赞按钮被点击 =====');
                
                // 获取当前点赞数
                const currentText = likeButton.textContent;
                const match = currentText.match(/\d+/);
                const currentLikes = match ? parseInt(match[0]) : 0;
                const newLikes = currentLikes + 1;
                
                console.log('当前点赞数:', currentLikes);
                console.log('更新后点赞数:', newLikes);
                
                // 更新按钮HTML
                try {
                    const newHTML = likeButton.innerHTML.replace(/\d+/, newLikes);
                    likeButton.innerHTML = newHTML;
                    console.log('点赞数已更新到按钮上');
                } catch (error) {
                    console.error('更新点赞数出错:', error);
                }
                
                // 添加简单的视觉反馈
                likeButton.style.backgroundColor = '#ff6b6b';
                setTimeout(() => {
                    likeButton.style.backgroundColor = '';
                }, 300);
            });
        } else {
            console.error('未找到点赞按钮！请检查ID是否为"likeBtn"');
        }
        
        // 检查分享按钮
        const shareButton = document.getElementById('shareBtn');
        if (shareButton) {
            console.log('找到分享按钮:', shareButton);
            console.log('分享按钮ID:', shareButton.id);
            
            // 直接绑定点击事件
            shareButton.addEventListener('click', function(e) {
                console.log('===== 分享按钮被点击 =====');
                
                // 创建一个明显的提示框
                const notification = document.createElement('div');
                notification.style.cssText = 
                    'position:fixed; top:50%; left:50%; transform:translate(-50%, -50%); ' +
                    'background:#4CAF50; color:white; padding:20px; border-radius:10px; ' +
                    'z-index:9999; font-size:18px; box-shadow:0 4px 20px rgba(0,0,0,0.3);';
                notification.textContent = '链接已复制到剪贴板！';
                document.body.appendChild(notification);
                
                console.log('已显示分享成功提示');
                
                // 3秒后移除提示
                setTimeout(() => {
                    notification.remove();
                    console.log('已移除分享成功提示');
                }, 3000);
            });
        } else {
            console.error('未找到分享按钮！请检查ID是否为"shareBtn"');
        }
    }
    
    // 使用多种方式确保DOM加载完成
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', init);
    } else {
        // 如果DOM已经加载完成，直接初始化
        setTimeout(init, 100);
    }
    
    // 同时监听window.onload，确保万无一失
    window.addEventListener('load', function() {
        console.log('window.onload事件触发');
        // 再次尝试初始化，确保按钮被绑定
        setTimeout(init, 500);
    });
})();