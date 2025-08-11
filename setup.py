#!/usr/bin/env python3
"""
🚀 Google Imagen Ultra - 初始化脚本
一键安装和配置，完美的用户体验！
"""

import os
import sys
import subprocess
import json
from pathlib import Path

def print_banner():
    """显示欢迎横幅"""
    print("=" * 60)
    print("🎨 Google Imagen Ultra Generator")
    print("   一键初始化脚本")
    print("=" * 60)

def check_python_version():
    """检查 Python 版本"""
    if sys.version_info < (3, 8):
        print("❌ 错误: 需要 Python 3.8 或更高版本")
        print(f"   当前版本: {sys.version}")
        sys.exit(1)
    else:
        print(f"✅ Python 版本: {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")

def install_dependencies():
    """安装依赖包"""
    print("\n📦 安装依赖包...")
    
    try:
        # 升级 pip
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "pip"])
        
        # 安装核心依赖
        core_packages = [
            "google-generativeai>=0.3.0",
            "python-dotenv>=1.0.0", 
            "Pillow>=10.1.0",
            "requests>=2.31.0"
        ]
        
        for package in core_packages:
            print(f"   安装 {package}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        
        print("✅ 依赖包安装完成！")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ 依赖安装失败: {e}")
        return False

def get_gemini_api_key():
    """获取用户的 Gemini API Key"""
    print("\n🔑 配置 Gemini API Key")
    print("   如果你还没有 API Key，请访问:")
    print("   👉 https://makersuite.google.com/app/apikey")
    print()
    
    while True:
        api_key = input("请输入你的 Gemini API Key: ").strip()
        
        if not api_key:
            print("❌ API Key 不能为空，请重新输入")
            continue
            
        if len(api_key) < 20:
            print("❌ API Key 格式不正确，请检查后重新输入")
            continue
            
        # 简单验证 API Key 格式
        if not api_key.startswith('AI'):
            confirm = input("⚠️  这个 API Key 格式看起来不太对，确定要继续吗？ (y/n): ")
            if confirm.lower() != 'y':
                continue
        
        return api_key

def create_env_file(api_key):
    """创建 .env 配置文件"""
    print("\n📝 创建配置文件...")
    
    env_content = f"""# Google Imagen Ultra 配置文件
# 🔑 API Key (必需)
GEMINI_API_KEY={api_key}

# 📊 图像设置 (可选，已有默认值)
DEFAULT_IMAGE_RATIO=16:9
DEFAULT_IMAGE_QUALITY=high
DEFAULT_IMAGE_SIZE=1024x576
DEFAULT_OUTPUT_FORMAT=PNG

# 🎨 风格设置
DEFAULT_ART_STYLE=photorealistic
DEFAULT_STYLE=photorealistic
DEFAULT_LIGHTING=natural
DEFAULT_COLOR_SCHEME=vibrant
DEFAULT_MOOD=neutral

# 📁 输出设置
OUTPUT_DIRECTORY=./generated_images
SAVE_METADATA=true
ADD_TIMESTAMP=true
IMAGE_PREFIX=imagen_

# 📈 质量参数
DEFAULT_GUIDANCE_SCALE=7.5
DEFAULT_NUM_INFERENCE_STEPS=50
DEFAULT_BATCH_SIZE=1

# 🛡️ 安全过滤
ADULT_CONTENT_FILTER=true
VIOLENCE_FILTER=true
SAFETY_FILTER_LEVEL=block_few

# 🔧 高级选项
ENHANCE_DETAILS=true
REDUCE_NOISE=true
AUTO_ENHANCE_PROMPTS=true
ENABLE_DEBUG=false

# 💰 成本控制
MAX_DAILY_REQUESTS=100
ENABLE_COST_TRACKING=true
"""
    
    with open('.env', 'w', encoding='utf-8') as f:
        f.write(env_content)
    
    print("✅ .env 文件创建完成！")

def create_directories():
    """创建必要的目录"""
    print("\n📁 创建目录结构...")
    
    directories = [
        'generated_images',
        'logs', 
        'config',
        'tests'
    ]
    
    for dir_name in directories:
        os.makedirs(dir_name, exist_ok=True)
        print(f"   ✅ {dir_name}/")

def test_installation():
    """测试安装是否成功"""
    print("\n🧪 测试安装...")
    
    try:
        import google.generativeai as genai
        from dotenv import load_dotenv
        print("✅ 核心模块导入成功")
        
        # 测试 .env 文件
        load_dotenv()
        api_key = os.getenv('GEMINI_API_KEY')
        if api_key:
            print("✅ API Key 配置成功")
        else:
            print("❌ API Key 未找到")
            return False
            
        return True
        
    except ImportError as e:
        print(f"❌ 模块导入失败: {e}")
        return False

def create_run_script():
    """创建运行脚本"""
    print("\n📜 创建运行脚本...")
    
    # 创建简单的运行脚本
    run_content = '''#!/usr/bin/env python3
"""
🚀 Google Imagen Ultra - 运行脚本
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from imagen_generator import GoogleImagenGenerator

def main():
    print("🎨 Google Imagen Ultra Generator")
    print("=" * 40)
    
    # 获取用户输入
    prompt = input("请输入图像描述 (prompt): ")
    if not prompt:
        print("❌ 描述不能为空")
        return
    
    # 可选参数
    style = input("艺术风格 (留空=photorealistic): ").strip() or "photorealistic"
    
    # 初始化生成器
    generator = GoogleImagenGenerator()
    
    # 生成图像
    print(f"\\n🎯 生成中...")
    result = generator.generate_image(
        prompt=prompt,
        art_style=style
    )
    
    if result['success']:
        img_path = result['results'][0]['filepath']
        print(f"✅ 图片生成成功!")
        print(f"📁 保存位置: {img_path}")
        print(f"⏱️  生成时间: {result['generation_time']:.2f}秒")
    else:
        print(f"❌ 生成失败: {result['error']}")

if __name__ == "__main__":
    main()
'''
    
    with open('run.py', 'w', encoding='utf-8') as f:
        f.write(run_content)
    
    # 添加执行权限
    if os.name != 'nt':  # 非 Windows
        os.chmod('run.py', 0o755)
    
    print("✅ run.py 创建完成！")

def main():
    """主初始化流程"""
    print_banner()
    
    # 1. 检查 Python 版本
    check_python_version()
    
    # 2. 安装依赖
    if not install_dependencies():
        print("\n❌ 初始化失败：依赖安装出错")
        sys.exit(1)
    
    # 3. 获取 API Key
    api_key = get_gemini_api_key()
    
    # 4. 创建配置文件
    create_env_file(api_key)
    
    # 5. 创建目录结构
    create_directories()
    
    # 6. 创建运行脚本
    create_run_script()
    
    # 7. 测试安装
    if not test_installation():
        print("\n❌ 初始化失败：测试不通过")
        sys.exit(1)
    
    # 8. 显示完成信息
    print("\n" + "=" * 60)
    print("🎉 初始化完成！")
    print("=" * 60)
    print()
    print("📚 使用方法:")
    print("   1. 快速生成: python run.py")
    print("   2. 示例代码: python examples/quick_start.py")
    print("   3. 详细示例: python examples/example_usage.py")
    print()
    print("📁 文件结构:")
    print("   • .env          - 配置文件")
    print("   • run.py        - 快速运行") 
    print("   • generated_images/ - 输出目录")
    print("   • src/          - 源代码")
    print("   • examples/     - 示例代码")
    print()
    print("💡 提示:")
    print("   • 所有配置都保存在 .env 文件中")
    print("   • 生成的图片保存在 generated_images/ 目录")
    print("   • 可以修改 .env 文件来调整默认参数")
    print()
    print("🚀 现在就开始生成图片吧:")
    print("   python run.py")
    print()

if __name__ == "__main__":
    main()