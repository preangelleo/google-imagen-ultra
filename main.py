#!/usr/bin/env python3
"""
🎨 Google Imagen-4 Generator - 主入口文件
选择你想要的功能
"""

import os
import sys

def show_banner():
    """显示欢迎信息"""
    print("🎨 Google Imagen-4 Generator")
    print("=" * 50)
    print("使用最新 Google Imagen-4 模型的AI图片生成器")
    print("集成专业 image_optimizer_prompt.py 优化系统")
    print("=" * 50)

def show_menu():
    """显示主菜单"""
    print("\n📋 请选择功能:")
    print()
    print("1️⃣  首次使用 - 初始化和配置")
    print("2️⃣  开始生成图片 - 简单交互模式")
    print("3️⃣  查看帮助 - 参数说明")
    print("4️⃣  退出")
    print()

def run_setup():
    """运行初始化"""
    print("🚀 运行初始化程序...")
    os.system("python setup.py")

# 删除了 run_full_example 函数

def run_quick_generation():
    """快速生成模式"""
    print("⚡ 快速生成模式")
    print("-" * 30)
    
    try:
        sys.path.append('src')
        from clean_imagen_generator import CleanImagenGenerator
        
        # 获取用户输入
        prompt = input("请输入图片描述: ").strip()
        if not prompt:
            print("❌ 描述不能为空")
            return
        
        # 选择宽高比
        print("\n📐 选择宽高比:")
        print("1. 16:9 (宽屏) 2. 1:1 (方形) 3. 9:16 (竖屏) 4. 3:4 (手机竖屏)")
        choice = input("选择 (默认1): ").strip() or "1"
        
        ratios = {"1": "16:9", "2": "1:1", "3": "9:16", "4": "3:4"}
        aspect_ratio = ratios.get(choice, "16:9")
        
        # 是否优化
        optimize = input("\n🔧 使用专业AI优化提示词? (Y/n): ").strip().lower()
        optimize_prompt = optimize != 'n'
        
        print(f"\n🎯 开始生成...")
        print(f"   描述: {prompt}")
        print(f"   比例: {aspect_ratio}")
        print(f"   优化: {'是' if optimize_prompt else '否'}")
        
        # 生成图片
        generator = CleanImagenGenerator()
        result = generator.generate_image(
            prompt=prompt,
            aspect_ratio=aspect_ratio,
            optimize_prompt=optimize_prompt
        )
        
        if result['success']:
            img = result['results'][0]
            print(f"\n✅ 生成成功!")
            print(f"📁 文件: {img['filename']}")
            print(f"📐 尺寸: {img['image_size']}")
            print(f"⏱️  耗时: {result['generation_time']:.1f}s")
            
            if optimize_prompt:
                print(f"🔧 优化后提示词: {img['final_prompt'][:80]}...")
                
        else:
            print(f"❌ 生成失败: {result['error']}")
            
    except Exception as e:
        print(f"❌ 错误: {e}")
        print("💡 请先运行初始化: python setup.py")

def show_help():
    """显示帮助信息"""
    print("📚 参数说明")
    print("-" * 40)
    print("🔧 支持的参数:")
    print("   • prompt (必需): 图片描述")
    print("   • aspect_ratio: 宽高比 16:9, 1:1, 9:16, 3:4, 4:3")
    print("   • number_of_images: 数量 1-4") 
    print("   • optimize_prompt: AI优化 True/False")
    print("   • person_generation: 人物生成 allow_adult/dont_allow/allow_all")
    print()
    print("🎨 使用的模型:")
    print("   • Google Imagen-4 (imagen-4.0-generate-preview-06-06)")
    print("   • 专业 image_optimizer_prompt.py 优化系统")
    print()
    print("📁 输出目录: ./generated_images/")
    print("📝 每张图片都有对应的 metadata.json 文件")

def main():
    """主函数"""
    show_banner()
    
    while True:
        show_menu()
        
        try:
            choice = input("请选择 (1-4): ").strip()
            
            if choice == "1":
                run_setup()
            elif choice == "2":
                run_quick_generation()
            elif choice == "3":
                show_help()
            elif choice == "4":
                print("👋 再见！")
                break
            else:
                print("❌ 无效选择，请输入 1-4")
                
        except KeyboardInterrupt:
            print("\n👋 用户取消，再见！")
            break
        except Exception as e:
            print(f"❌ 错误: {e}")
        
        input("\n按回车键继续...")

if __name__ == "__main__":
    main()