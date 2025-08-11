# 🎨 Google Imagen-4 Generator

> 使用最新 Google Imagen-4 模型的简洁AI图片生成器

## ✨ 核心特性

- 🔥 **最新模型**: Google Imagen-4 - 最佳图片质量
- 🎯 **专业 Prompt 优化**: 集成专业的 `image_optimizer_prompt.py` 系统
- 🧠 **AI智能优化**: 结构化提示词优化，包含主体/环境/构图/风格分析
- ⚡ **简洁API**: 只保留真正有用的参数
- 📐 **多种比例**: 支持 1:1, 3:4, 4:3, 9:16, 16:9
- 🔄 **批量生成**: 一次生成 1-4 张图片

## 🚀 快速开始

### 方法1: 主入口（推荐）
```bash
python main.py
```

选择你需要的功能：
- 1️⃣ 首次使用 - 初始化和配置
- 2️⃣ 开始生成图片 - 简单交互模式
- 3️⃣ 查看帮助 - 参数说明  
- 4️⃣ 退出

### 方法2: 直接使用
```python
from src.clean_imagen_generator import CleanImagenGenerator

# 初始化
generator = CleanImagenGenerator()

# 生成图片
result = generator.generate_image("A cute robot in a candy factory")

if result['success']:
    print(f"✅ 图片已保存: {result['results'][0]['filename']}")
```

## 📋 文件说明

| 文件 | 用途 | 何时使用 |
|------|------|----------|
| `main.py` | **主入口** | 总是从这里开始 |
| `setup.py` | 初始化配置 | 首次使用时运行 |
| `usage_example.py` | 完整示例 | 学习所有功能和参数 |
| `image_optimizer_prompt.py` | 优化系统 | 可修改定制优化规则 |

## 📐 支持的参数

| 参数 | 默认值 | 选项 | 说明 |
|------|--------|------|------|
| `prompt` | 必需 | - | 图片描述 |
| `aspect_ratio` | "16:9" | 1:1, 3:4, 4:3, 9:16, 16:9 | 宽高比 |
| `number_of_images` | 1 | 1-4 | 生成数量 |
| `optimize_prompt` | True | True/False | AI优化提示词 |
| `person_generation` | "allow_adult" | dont_allow, allow_adult, allow_all | 人物生成 |

## 🔧 专业 AI 提示词优化

**优化前**: `"robot cooking"`

**优化后**:
```
**Main Subject:**
A sleek, modern robot chef with polished chrome finish...

**Setting & Environment:**  
A brightly lit, futuristic kitchen with minimalist design...

**Composition & Lighting:**
Medium shot with robot as primary focus...

**Style & Details:**
3D animated cartoon style like Pixar/Disney animation...
```

### 优化特性
- 🎨 艺术风格保护和增强
- 👤 代词消除 (他/她 → 具体描述) 
- 📝 角色名称转换为视觉描述
- 🎭 完整场景语境构建
- 📐 专业构图和光线规划

## 📊 输出文件

生成的文件：
```
generated_images/
├── imagen_20250811_143022.png          # 生成的图片
├── imagen_20250811_143022_metadata.json # 详细元数据
└── ...
```

## 🖼️ 样本图片展示

查看 **39 张** 高质量生成样本，展示 Imagen-4 的强大能力：

**[📸 完整样本图片库 →](docs/SAMPLE_IMAGES.md)**

### 🌟 精选样本预览

| 机器人厨师 | 糖果工厂 | 未来厨师 | 赛博朋克城市 |
|-----------|---------|---------|--------------|
| ![Robot Chef](https://api.sumatman.ai/image/20250812_002224_imagen_20250811_234006.jpg) | ![Candy Factory](https://api.sumatman.ai/image/20250812_002217_test_20250811_233548.jpg) | ![Future Chef](https://api.sumatman.ai/image/20250812_002236_robot_chef_20250811_234525.jpg) | ![Cyberpunk](https://api.sumatman.ai/image/20250812_002154_imagen_20250811_234650.jpg) |

**样本数据**: 96.5% 压缩率 | 1408×768 分辨率 | ~11秒生成时间

## 💡 使用建议

1. **新用户**: 运行 `python main.py` 选择选项1初始化
2. **日常使用**: 选择选项2开始生成图片
3. **参数学习**: 选择选项3查看帮助，或查看 `usage_example.py`
4. **样本参考**: 查看 [SAMPLE_IMAGES.md](docs/SAMPLE_IMAGES.md) 学习提示词优化
5. **定制优化**: 修改 `image_optimizer_prompt.py`

## 📈 性能数据

- **生成速度**: ~10-15秒/张
- **图片质量**: 1408x768 (16:9) 或其他比例  
- **模型**: imagen-4.0-generate-preview-06-06
- **支持语言**: 中文、英文
- **样本展示**: 39张高质量样本图片

---

**🎨 从 `python main.py` 开始你的AI艺术创作之旅！**  
**📸 浏览 [样本图片库](docs/SAMPLE_IMAGES.md) 获得灵感**