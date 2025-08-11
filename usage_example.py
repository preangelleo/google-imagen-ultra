#!/usr/bin/env python3
"""
🎨 Google Imagen-4 Usage Example
所有支持的参数和默认值的完整示例
"""

import sys
import os
sys.path.append('src')

from clean_imagen_generator import CleanImagenGenerator

def basic_example():
    """基础使用 - 最简单的调用"""
    print("=" * 50)
    print("📖 基础使用示例")
    print("=" * 50)
    
    generator = CleanImagenGenerator()
    
    # 最简单的调用 - 只需要 prompt
    result = generator.generate_image(
        prompt="A cute robot reading a book in a cozy library"
    )
    
    if result['success']:
        print(f"✅ 生成成功: {result['results'][0]['filename']}")
        print(f"⏱️  耗时: {result['generation_time']:.1f}s")
    else:
        print(f"❌ 失败: {result['error']}")

def all_parameters_example():
    """完整参数示例 - 展示所有支持的参数和默认值"""
    print("\n" + "=" * 50)
    print("📋 完整参数示例 - 所有支持的参数")
    print("=" * 50)
    
    generator = CleanImagenGenerator()
    
    # 展示所有参数的完整调用
    result = generator.generate_image(
        # ===== 必需参数 =====
        prompt="A futuristic robot chef cooking in a high-tech kitchen with glowing ingredients",
        
        # ===== 可选参数 (显示默认值) =====
        
        # 图片宽高比 - 默认: "16:9"
        # 支持: "1:1", "3:4", "4:3", "9:16", "16:9"
        aspect_ratio="16:9",
        
        # 生成图片数量 - 默认: 1
        # 范围: 1-4 张
        number_of_images=1,
        
        # 人物生成设置 - 默认: "allow_adult"
        # 选项: "dont_allow", "allow_adult", "allow_all"
        person_generation="allow_adult",
        
        # 是否AI优化提示词 - 默认: True
        # 使用 Gemini 来智能优化你的 prompt
        optimize_prompt=True,
        
        # 输出目录 - 默认: "./generated_images"
        output_directory="./generated_images",
        
        # 文件名前缀 - 默认: "imagen_"
        image_prefix="robot_chef_"
    )
    
    print("📋 使用的参数:")
    print(f"   • aspect_ratio: 16:9 (支持: 1:1, 3:4, 4:3, 9:16, 16:9)")
    print(f"   • number_of_images: 1 (范围: 1-4)")
    print(f"   • person_generation: allow_adult (选项: dont_allow, allow_adult, allow_all)")
    print(f"   • optimize_prompt: True (AI智能优化)")
    print(f"   • output_directory: ./generated_images")
    print(f"   • image_prefix: robot_chef_")
    
    if result['success']:
        print(f"\n✅ 生成成功!")
        for img in result['results']:
            print(f"📁 {img['filename']} - {img['image_size']}")
            print(f"🔧 优化后prompt: {img['final_prompt'][:80]}...")
    else:
        print(f"❌ 失败: {result['error']}")

def batch_generation_example():
    """批量生成示例"""
    print("\n" + "=" * 50)
    print("🔄 批量生成示例")
    print("=" * 50)
    
    generator = CleanImagenGenerator()
    
    # 生成4张不同宽高比的图片
    test_cases = [
        {"prompt": "Square robot portrait", "aspect_ratio": "1:1"},
        {"prompt": "Tall robot standing", "aspect_ratio": "9:16"}, 
        {"prompt": "Wide robot landscape", "aspect_ratio": "16:9"},
        {"prompt": "Mobile robot scene", "aspect_ratio": "3:4"}
    ]
    
    for i, case in enumerate(test_cases, 1):
        print(f"\n🎯 测试 {i}/4: {case['aspect_ratio']} - {case['prompt']}")
        
        result = generator.generate_image(
            prompt=case['prompt'],
            aspect_ratio=case['aspect_ratio'],
            image_prefix=f"test_{case['aspect_ratio'].replace(':', 'x')}_"
        )
        
        if result['success']:
            img = result['results'][0]
            print(f"✅ 成功: {img['filename']} ({img['image_size'][0]}x{img['image_size'][1]})")
        else:
            print(f"❌ 失败: {result['error']}")

def parameter_reference():
    """参数参考表"""
    print("\n" + "=" * 50)
    print("📚 参数参考表")
    print("=" * 50)
    
    params = [
        {
            "参数名": "prompt",
            "类型": "str",
            "必需": "是",
            "默认值": "无",
            "说明": "图片描述，支持中英文"
        },
        {
            "参数名": "aspect_ratio", 
            "类型": "str",
            "必需": "否",
            "默认值": "16:9",
            "说明": "宽高比: 1:1(方形), 3:4(竖屏), 4:3(横屏), 9:16(手机竖屏), 16:9(宽屏)"
        },
        {
            "参数名": "number_of_images",
            "类型": "int", 
            "必需": "否",
            "默认值": "1",
            "说明": "生成图片数量，范围 1-4"
        },
        {
            "参数名": "person_generation",
            "类型": "str",
            "必需": "否", 
            "默认值": "allow_adult",
            "说明": "人物生成: dont_allow(禁止), allow_adult(成人), allow_all(所有)"
        },
        {
            "参数名": "optimize_prompt",
            "类型": "bool",
            "必需": "否",
            "默认值": "True", 
            "说明": "是否用AI优化提示词（推荐开启）"
        },
        {
            "参数名": "output_directory",
            "类型": "str",
            "必需": "否",
            "默认值": "./generated_images",
            "说明": "图片保存目录"
        },
        {
            "参数名": "image_prefix",
            "类型": "str",
            "必需": "否", 
            "默认值": "imagen_",
            "说明": "文件名前缀"
        }
    ]
    
    # 打印参数表
    print(f"{'参数名':<20} {'类型':<8} {'必需':<6} {'默认值':<15} {'说明'}")
    print("-" * 80)
    for param in params:
        print(f"{param['参数名']:<20} {param['类型']:<8} {param['必需']:<6} {param['默认值']:<15} {param['说明']}")

def quick_test():
    """快速测试"""
    print("\n" + "=" * 50)
    print("⚡ 快速测试")
    print("=" * 50)
    
    generator = CleanImagenGenerator()
    
    # 快速测试不同场景
    prompts = [
        "A happy robot playing with colorful balloons",
        "Cyberpunk cityscape with neon lights at night", 
        "Peaceful zen garden with a small bridge"
    ]
    
    for i, prompt in enumerate(prompts, 1):
        print(f"\n🎯 测试 {i}: {prompt[:40]}...")
        
        result = generator.generate_image(
            prompt=prompt,
            aspect_ratio="16:9",
            optimize_prompt=True
        )
        
        if result['success']:
            print(f"✅ 成功 - 耗时: {result['generation_time']:.1f}s")
        else:
            print(f"❌ 失败: {result['error']}")
    
    # 显示统计
    stats = generator.get_stats()
    print(f"\n📊 总计生成: {stats['total_generated']} 张图片")

def main():
    """运行所有示例"""
    print("🎨 Google Imagen-4 完整使用示例")
    print("使用最新的 Imagen-4 模型，提供最佳图片质量")
    print("🔧 集成专业的 image_optimizer_prompt.py 智能优化系统")
    
    try:
        # 1. 基础示例
        basic_example()
        
        # 2. 完整参数示例  
        all_parameters_example()
        
        # 3. 批量生成示例
        batch_generation_example()
        
        # 4. 参数参考表
        parameter_reference()
        
        # 5. 快速测试
        quick_test()
        
        print("\n" + "=" * 50)
        print("🎉 所有示例运行完成！")
        print("📁 生成的图片保存在 ./generated_images/ 目录")
        print("📝 每张图片都有对应的 metadata.json 文件")
        print("🔧 运行 python professional_optimizer_demo.py 查看专业优化演示")
        print("📖 可修改 image_optimizer_prompt.py 定制优化规则")
        print("=" * 50)
        
    except Exception as e:
        print(f"\n❌ 示例运行出错: {e}")
        print("💡 请确保已设置 GEMINI_API_KEY 环境变量")

if __name__ == "__main__":
    main()