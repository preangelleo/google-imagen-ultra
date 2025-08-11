#!/usr/bin/env python3
"""
🎨 Google Imagen Generator - Clean Implementation
使用最新 Imagen-4 模型，只保留有用的参数
"""

import os
import time
import json
from datetime import datetime
from typing import Optional, List, Dict, Any
import logging
from pathlib import Path
import sys

from google import genai
from google.genai import types
from PIL import Image
import io
from dotenv import load_dotenv

# 导入专业的 image optimizer prompt
try:
    from image_optimizer_prompt import SYSTEM_PROMPT_STRUCTURED_IMAGE_DESCRIPTION
except ImportError:
    # 如果无法导入，从上级目录尝试
    sys.path.append('..')
    from image_optimizer_prompt import SYSTEM_PROMPT_STRUCTURED_IMAGE_DESCRIPTION


class CleanImagenGenerator:
    """
    简洁的 Google Imagen-4 生成器
    只保留真正有用的功能和参数
    """
    
    def __init__(self, api_key: Optional[str] = None):
        """
        初始化生成器
        
        Args:
            api_key: Gemini API Key
        """
        load_dotenv()
        
        # 基本配置
        self.api_key = api_key or os.getenv('GEMINI_API_KEY')
        if not self.api_key:
            raise ValueError("需要 GEMINI_API_KEY")
        
        # 初始化客户端
        self.client = genai.Client(api_key=self.api_key)
        
        # 使用最佳模型：Imagen-4
        self.model_name = "imagen-4.0-generate-preview-06-06"
        
        # 设置日志
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
        
        # 默认配置
        self.default_config = {
            'output_directory': './generated_images',
            'save_metadata': True,
            'image_prefix': 'imagen_'
        }
        
        # 统计
        self.generation_count = 0
        
        self.logger.info(f"✅ 初始化完成，使用模型: {self.model_name}")
    
    def optimize_prompt(self, prompt: str) -> str:
        """
        使用专业的 Image Optimizer 优化提示词
        
        Args:
            prompt: 原始提示词
            
        Returns:
            优化后的提示词
        """
        try:
            # 使用你的专业 image optimizer prompt
            full_instruction = SYSTEM_PROMPT_STRUCTURED_IMAGE_DESCRIPTION + f"\n\nUser input: {prompt}"
            
            response = self.client.models.generate_content(
                model="gemini-2.0-flash-exp",
                contents=full_instruction
            )
            
            optimized = response.candidates[0].content.parts[0].text.strip()
            self.logger.info(f"🔧 专业Prompt优化: {prompt[:30]}... -> {optimized[:50]}...")
            return optimized
            
        except Exception as e:
            self.logger.warning(f"Prompt优化失败: {e}, 使用原始prompt")
            return prompt
    
    def generate_image(self, 
                      prompt: str,
                      aspect_ratio: str = "16:9",
                      number_of_images: int = 1,
                      person_generation: str = "allow_adult",
                      optimize_prompt: bool = True,
                      output_directory: Optional[str] = None,
                      image_prefix: str = "imagen_") -> Dict[str, Any]:
        """
        生成图片 - 只保留真正有用的参数
        
        Args:
            prompt: 图片描述
            aspect_ratio: 宽高比 ("1:1", "3:4", "4:3", "9:16", "16:9")
            number_of_images: 图片数量 (1-4)
            person_generation: 人物生成 ("dont_allow", "allow_adult", "allow_all") 
            optimize_prompt: 是否用AI优化提示词
            output_directory: 输出目录
            image_prefix: 文件名前缀
            
        Returns:
            生成结果字典
        """
        
        if not prompt.strip():
            raise ValueError("Prompt 不能为空")
        
        # 参数验证
        valid_ratios = ["1:1", "3:4", "4:3", "9:16", "16:9"]
        if aspect_ratio not in valid_ratios:
            raise ValueError(f"aspect_ratio 必须是: {valid_ratios}")
            
        if not 1 <= number_of_images <= 4:
            raise ValueError("number_of_images 必须在 1-4 之间")
        
        valid_person_gen = ["dont_allow", "allow_adult", "allow_all"]
        if person_generation not in valid_person_gen:
            raise ValueError(f"person_generation 必须是: {valid_person_gen}")
        
        # 使用配置
        output_dir = output_directory or self.default_config['output_directory']
        os.makedirs(output_dir, exist_ok=True)
        
        # 优化提示词
        final_prompt = self.optimize_prompt(prompt) if optimize_prompt else prompt
        
        try:
            start_time = time.time()
            self.logger.info(f"🎨 开始生成 {number_of_images} 张图片...")
            
            # 调用 Imagen-4 API
            response = self.client.models.generate_images(
                model=self.model_name,
                prompt=final_prompt,
                config=types.GenerateImagesConfig(
                    number_of_images=number_of_images,
                    aspect_ratio=aspect_ratio,
                    person_generation=person_generation
                )
            )
            
            # 处理结果
            results = []
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            
            for i, generated_image in enumerate(response.generated_images):
                # 打开图片
                image = Image.open(io.BytesIO(generated_image.image.image_bytes))
                
                # 生成文件名
                if number_of_images > 1:
                    filename = f"{image_prefix}{timestamp}_{i+1:03d}.png"
                else:
                    filename = f"{image_prefix}{timestamp}.png"
                
                filepath = os.path.join(output_dir, filename)
                
                # 保存图片
                image.save(filepath)
                
                # 结果信息
                result = {
                    'filepath': filepath,
                    'filename': filename,
                    'original_prompt': prompt,
                    'final_prompt': final_prompt,
                    'image_size': image.size,
                    'aspect_ratio': aspect_ratio,
                    'generation_time': time.time() - start_time,
                    'model': self.model_name
                }
                
                # 保存元数据
                if self.default_config['save_metadata']:
                    metadata_path = filepath.replace('.png', '_metadata.json')
                    with open(metadata_path, 'w', encoding='utf-8') as f:
                        json.dump(result, f, indent=2, ensure_ascii=False, default=str)
                
                results.append(result)
                self.logger.info(f"✅ 图片已保存: {filename} ({image.size[0]}x{image.size[1]})")
            
            generation_time = time.time() - start_time
            self.generation_count += len(results)
            
            self.logger.info(f"🎉 成功生成 {len(results)} 张图片，耗时 {generation_time:.1f}s")
            
            return {
                'success': True,
                'results': results,
                'generation_time': generation_time,
                'total_images': len(results)
            }
            
        except Exception as e:
            self.logger.error(f"生成失败: {e}")
            return {
                'success': False,
                'error': str(e),
                'prompt': prompt
            }
    
    def get_stats(self) -> Dict[str, Any]:
        """获取统计信息"""
        return {
            'total_generated': self.generation_count,
            'model_used': self.model_name
        }


def main():
    """使用示例"""
    
    # 初始化生成器
    generator = CleanImagenGenerator()
    
    # 生成示例
    result = generator.generate_image(
        prompt="一个可爱的机器人在糖果工厂里工作",
        aspect_ratio="16:9",
        number_of_images=2,
        optimize_prompt=True
    )
    
    if result['success']:
        print(f"✅ 成功生成 {result['total_images']} 张图片")
        for img in result['results']:
            print(f"📁 {img['filename']} - {img['image_size']}")
    else:
        print(f"❌ 失败: {result['error']}")


if __name__ == "__main__":
    main()