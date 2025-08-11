# Google Imagen 4 Ultra Generator

🎨 A comprehensive Python wrapper for Google's Imagen API with extensive customization options and 16:9 high-definition image generation.

## ✨ Features

- **🎯 Extensive Parameters**: 40+ customizable parameters with intelligent defaults
- **🎨 Multiple Art Styles**: Photorealistic, digital art, anime, oil painting, and more
- **⚙️ Smart Configuration**: Environment-based settings with .env support
- **📐 16:9 High-Definition**: Optimized for widescreen, high-quality outputs
- **🔄 Batch Generation**: Generate multiple images in a single request
- **📊 Performance Tracking**: Built-in statistics and generation history
- **🛡️ Safety Filters**: Comprehensive content safety controls
- **📝 Metadata Export**: Automatic metadata saving with each image
- **🚀 Easy to Use**: Simple API with sensible defaults

## 🚀 Quick Start

### 1. Installation

```bash
# Clone the repository
git clone <repository-url>
cd google-imagen-ultra

# Install dependencies
pip install -r requirements.txt
```

### 2. 获取 Gemini API Key（超简单！）

1. 访问 [Google AI Studio](https://makersuite.google.com/app/apikey)
2. 点击 "Create API Key" 
3. 复制你的 API Key

### 3. 环境配置

复制示例配置文件：

```bash
cp .env.example .env
```

编辑 `.env` 文件，只需填入你的 API Key：

```env
# 🔑 必需项 - 只需要这一个！
GEMINI_API_KEY=your-gemini-api-key-here

# 📝 可选项（已有默认值）
DEFAULT_IMAGE_RATIO=16:9
DEFAULT_ART_STYLE=photorealistic
OUTPUT_DIRECTORY=./generated_images
```

**就这么简单！** 不需要复杂的 Service Account 设置。

### 4. Basic Usage

```python
from src.imagen_generator import GoogleImagenGenerator

# Initialize generator
generator = GoogleImagenGenerator()

# Generate an image (only prompt is required!)
result = generator.generate_image(
    prompt="A beautiful sunset over mountains with a lake in the foreground"
)

if result['success']:
    print(f"Image saved to: {result['results'][0]['filepath']}")
```

## 📖 Examples

### Basic Generation
```python
# Minimal parameters - everything else uses smart defaults
generator.generate_image(
    prompt="A serene mountain lake at sunset"
)
```

### Style Variations
```python
# Same prompt, different artistic styles
generator.generate_image(
    prompt="A futuristic city with flying cars",
    art_style="cyberpunk",
    lighting="neon",
    mood="futuristic"
)
```

### Comprehensive Customization
```python
generator.generate_image(
    prompt="A majestic dragon flying over an ancient castle",
    
    # Style settings
    art_style="digital_art",
    lighting="dramatic",
    color_scheme="warm",
    mood="epic",
    camera_angle="low-angle",
    
    # Technical parameters
    guidance_scale=8.5,
    num_inference_steps=75,
    seed=42,
    
    # Enhancement options
    enhance_details=True,
    smart_framing=True,
    
    # Output settings
    image_prefix="fantasy_dragon",
    add_timestamp=True
)
```

### Batch Generation
```python
# Generate multiple variations
generator.generate_image(
    prompt="A cute robot assistant",
    batch_size=3,
    art_style="cartoon",
    mood="friendly"
)
```

## 🎨 Available Art Styles

- **photorealistic** - Photo-realistic images
- **digital_art** - Digital artwork style
- **oil_painting** - Traditional oil painting look
- **watercolor** - Soft watercolor effect
- **sketch** - Hand-drawn sketch style
- **anime** - Anime/manga style
- **cartoon** - Cartoon illustration
- **abstract** - Abstract art
- **minimalist** - Clean, minimal design
- **vintage** - Retro/vintage aesthetic
- **cinematic** - Movie-like quality

## ⚙️ Configuration Options

### Image Properties
- `aspect_ratio`: Image dimensions (default: 16:9)
- `quality`: Image quality level (high/medium/low)
- `size`: Pixel dimensions (default: 1024x576)
- `output_format`: File format (PNG/JPEG)

### Style Settings
- `art_style`: Overall artistic style
- `lighting`: Lighting conditions
- `color_scheme`: Color palette
- `mood`: Emotional tone
- `composition`: Layout style
- `camera_angle`: Viewing perspective

### Technical Parameters
- `guidance_scale`: How closely to follow the prompt (1-20)
- `num_inference_steps`: Generation quality vs speed (10-150)
- `seed`: Reproducibility control (-1 for random)
- `batch_size`: Number of images to generate

### Enhancement Options
- `enhance_details`: Add fine details
- `reduce_noise`: Noise reduction
- `smart_framing`: Intelligent cropping
- `enable_face_enhancement`: Improve facial features

### Safety Filters
- `adult_content_filter`: Block adult content
- `violence_filter`: Block violent imagery
- `hate_speech_filter`: Content moderation
- `safety_filter_level`: Overall safety level

## 📊 Performance Tracking

```python
# Get generation statistics
stats = generator.get_stats()
print(f"Total images generated: {stats['total_images']}")
print(f"Average generation time: {stats['avg_generation_time']:.2f}s")
```

## 🗂️ Output Organization

Generated images are automatically organized with:
- Timestamp-based naming
- Metadata JSON files
- Configurable output directory
- Batch numbering for multiple images

Example output structure:
```
generated_images/
├── imagen_20231201_143022_001.png
├── imagen_20231201_143022_001_metadata.json
├── imagen_20231201_143045_002.png
└── imagen_20231201_143045_002_metadata.json
```

## 🔧 Advanced Usage

### Custom Configuration Class
```python
from src.imagen_generator import ImageConfig

config = ImageConfig(
    prompt="Your prompt here",
    art_style="digital_art",
    aspect_ratio="16:9",
    quality="high",
    enhance_details=True
)

result = generator.generate_image(**asdict(config))
```

### Environment-Based Defaults
Set global defaults in your `.env` file:
```env
DEFAULT_ART_STYLE=photorealistic
DEFAULT_LIGHTING=natural
DEFAULT_COLOR_SCHEME=vibrant
DEFAULT_GUIDANCE_SCALE=7.5
```

## 📝 Metadata Export

Each generated image includes detailed metadata:
```json
{
  "filepath": "./generated_images/imagen_20231201_143022.png",
  "prompt": "Original user prompt",
  "enhanced_prompt": "AI-enhanced prompt with style information",
  "generation_time": 12.34,
  "config": {
    "art_style": "photorealistic",
    "aspect_ratio": "16:9",
    "quality": "high"
  }
}
```

## 🚨 Error Handling

The generator includes comprehensive error handling:
```python
result = generator.generate_image(prompt="Your prompt")

if result['success']:
    # Process successful results
    images = result['results']
else:
    # Handle errors
    print(f"Generation failed: {result['error']}")
```

## 💡 Tips for Best Results

1. **Descriptive Prompts**: Use detailed, specific descriptions
2. **Style Consistency**: Match art_style with the desired output
3. **Parameter Balance**: Higher guidance_scale = closer to prompt
4. **Batch Processing**: Use batch_size for variations
5. **Seed Control**: Use same seed for consistent results
6. **Quality Settings**: Higher steps = better quality (slower)

## 🔗 API Reference

### GoogleImagenGenerator Class

#### Methods:
- `generate_image(prompt, **kwargs)`: Main generation method
- `get_available_styles()`: List supported art styles
- `get_stats()`: Generation statistics
- `clear_history()`: Reset tracking data

#### Properties:
- `request_count`: Number of API calls made
- `generation_history`: List of past generations
- `default_config`: Current default settings

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📞 Support

For issues and questions:
1. Check the troubleshooting section
2. Review the examples
3. Open an issue on GitHub

---

**Made with ❤️ for creative AI image generation**