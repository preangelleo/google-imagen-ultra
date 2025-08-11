#!/usr/bin/env python3
"""
快速开始示例 - 只需要一个 Gemini API Key！
"""

import os
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from imagen_generator import GoogleImagenGenerator


def main():
    """最简单的使用方式"""
    
    print("🚀 Google Imagen Ultra 快速开始")
    print("=" * 40)
    
    # 方法1: 从环境变量读取 API Key
    try:
        generator = GoogleImagenGenerator()
        print("✅ 从 .env 文件读取配置")
    except Exception as e:
        print(f"❌ 配置读取失败: {e}")
        print("💡 请确保设置了 GEMINI_API_KEY 在 .env 文件中")
        return
    
    # 方法2: 直接传入 API Key (可选)
    # generator = GoogleImagenGenerator(api_key="your-api-key-here")
    
    # 生成第一张图片 - 只需要 prompt！
    print("\n🎨 生成第一张图片...")
    result = generator.generate_image(
        prompt="一个美丽的日落山景，湖水倒影"
    )
    
    if result['success']:
        img_path = result['results'][0]['filepath']
        print(f"✅ 图片生成成功!")
        print(f"📁 保存位置: {img_path}")
        print(f"⏱️  生成时间: {result['generation_time']:.2f}秒")
    else:
        print(f"❌ 生成失败: {result['error']}")
        return
    
    # 尝试不同风格
    print("\n🎨 尝试不同艺术风格...")
    styles = ["anime", "oil_painting", "digital_art"]
    
    for style in styles:
        print(f"生成 {style} 风格...")
        result = generator.generate_image(
            prompt="一只可爱的机器人在花园里",
            art_style=style,
            image_prefix=f"robot_{style}"
        )
        
        if result['success']:
            print(f"  ✅ {style}: {result['results'][0]['filename']}")
        else:
            print(f"  ❌ {style} 失败")
    
    # 显示统计信息
    stats = generator.get_stats()
    print(f"\n📊 生成统计:")
    print(f"   总计生成: {stats['total_images']} 张图片")
    print(f"   平均耗时: {stats['avg_generation_time']:.2f} 秒")
    
    print("\n🎉 快速开始完成!")
    print("💡 更多示例请运行: python examples/example_usage.py")


if __name__ == "__main__":
    main()