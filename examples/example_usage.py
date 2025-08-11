#!/usr/bin/env python3
"""
Google Imagen Ultra - Example Usage
Comprehensive examples showing different ways to use the image generator
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from imagen_generator import GoogleImagenGenerator, ImageConfig


def basic_example():
    """Basic image generation with minimal parameters"""
    print("=== Basic Example ===")
    
    generator = GoogleImagenGenerator()
    
    result = generator.generate_image(
        prompt="A serene mountain lake at sunset with reflection in the water"
    )
    
    if result['success']:
        print(f"✅ Generated {len(result['results'])} image(s)")
        for img in result['results']:
            print(f"📁 Saved: {img['filepath']}")
    else:
        print(f"❌ Failed: {result['error']}")


def style_variations_example():
    """Generate the same prompt in different artistic styles"""
    print("\n=== Style Variations Example ===")
    
    generator = GoogleImagenGenerator()
    
    base_prompt = "A futuristic city with flying cars and neon lights"
    styles = ["photorealistic", "digital_art", "anime", "oil_painting", "cyberpunk"]
    
    for style in styles:
        print(f"\n🎨 Generating in {style} style...")
        result = generator.generate_image(
            prompt=base_prompt,
            art_style=style,
            style=style,
            image_suffix=f"_{style}"
        )
        
        if result['success']:
            print(f"✅ {style}: {result['results'][0]['filepath']}")
        else:
            print(f"❌ {style} failed: {result['error']}")


def comprehensive_parameters_example():
    """Example with comprehensive parameter customization"""
    print("\n=== Comprehensive Parameters Example ===")
    
    generator = GoogleImagenGenerator()
    
    result = generator.generate_image(
        prompt="A majestic dragon flying over an ancient castle",
        
        # Style parameters
        art_style="digital_art",
        style="fantasy",
        lighting="dramatic",
        color_scheme="warm",
        mood="epic",
        composition="dynamic",
        camera_angle="low-angle",
        depth_of_field="shallow",
        
        # Technical parameters
        guidance_scale=8.5,
        num_inference_steps=75,
        seed=42,
        
        # Enhancement options
        enhance_details=True,
        reduce_noise=True,
        smart_framing=True,
        
        # Output options
        add_timestamp=True,
        image_prefix="fantasy_dragon",
        save_metadata=True,
        
        # Quality settings
        quality="high",
        aspect_ratio="16:9",
        
        # Negative prompting
        negative_prompt="blurry, low quality, cartoon, anime, sketch, bad anatomy"
    )
    
    if result['success']:
        img = result['results'][0]
        print(f"✅ High-quality dragon image generated!")
        print(f"📁 File: {img['filepath']}")
        print(f"⏱️  Generation time: {result['generation_time']:.2f}s")
        print(f"📝 Enhanced prompt: {img['enhanced_prompt'][:100]}...")
    else:
        print(f"❌ Failed: {result['error']}")


def batch_generation_example():
    """Generate multiple images in one request"""
    print("\n=== Batch Generation Example ===")
    
    generator = GoogleImagenGenerator()
    
    result = generator.generate_image(
        prompt="A cute robot assistant helping with daily tasks",
        batch_size=3,
        art_style="cartoon",
        mood="friendly",
        color_scheme="bright",
        add_timestamp=True,
        image_prefix="robot_assistant"
    )
    
    if result['success']:
        print(f"✅ Generated {len(result['results'])} images in batch")
        for i, img in enumerate(result['results'], 1):
            print(f"📁 Image {i}: {img['filepath']}")
    else:
        print(f"❌ Failed: {result['error']}")


def cinematic_example():
    """Cinematic style image generation"""
    print("\n=== Cinematic Example ===")
    
    generator = GoogleImagenGenerator()
    
    result = generator.generate_image(
        prompt="A lone astronaut walking on Mars surface with Earth visible in the sky",
        
        # Cinematic settings
        art_style="cinematic",
        style="sci-fi",
        lighting="dramatic",
        color_scheme="desaturated",
        mood="mysterious",
        composition="rule_of_thirds",
        camera_angle="wide-angle",
        depth_of_field="deep",
        
        # High quality settings
        guidance_scale=9.0,
        num_inference_steps=100,
        enhance_details=True,
        
        # Output
        image_prefix="mars_astronaut",
        quality="high"
    )
    
    if result['success']:
        img = result['results'][0]
        print(f"✅ Cinematic Mars scene generated!")
        print(f"📁 File: {img['filepath']}")
        print(f"🎬 Style: Cinematic sci-fi")
    else:
        print(f"❌ Failed: {result['error']}")


def portrait_example():
    """Portrait photography style example"""
    print("\n=== Portrait Example ===")
    
    generator = GoogleImagenGenerator()
    
    result = generator.generate_image(
        prompt="Professional headshot of a confident businesswoman",
        
        # Portrait settings
        art_style="photorealistic",
        style="portrait",
        lighting="soft",
        color_scheme="natural",
        mood="confident",
        composition="centered",
        camera_angle="eye-level",
        depth_of_field="shallow",
        
        # Face enhancement
        enable_face_enhancement=True,
        
        # Quality
        guidance_scale=7.0,
        enhance_details=True,
        reduce_noise=True,
        
        # Output
        image_prefix="business_portrait",
        aspect_ratio="3:4"
    )
    
    if result['success']:
        img = result['results'][0]
        print(f"✅ Professional portrait generated!")
        print(f"📁 File: {img['filepath']}")
        print(f"👤 Aspect ratio: 3:4 (portrait)")
    else:
        print(f"❌ Failed: {result['error']}")


def creative_prompts_example():
    """Examples with creative and complex prompts"""
    print("\n=== Creative Prompts Example ===")
    
    generator = GoogleImagenGenerator()
    
    creative_prompts = [
        {
            "prompt": "A steampunk library with floating books and brass gears",
            "style": "steampunk",
            "prefix": "steampunk_library"
        },
        {
            "prompt": "Underwater city with bioluminescent creatures and coral buildings",
            "style": "fantasy",
            "prefix": "underwater_city"
        },
        {
            "prompt": "Minimalist zen garden with single tree and stone path",
            "style": "minimalist",
            "prefix": "zen_garden"
        }
    ]
    
    for i, prompt_config in enumerate(creative_prompts, 1):
        print(f"\n🎨 Creative prompt {i}: {prompt_config['prompt'][:50]}...")
        
        result = generator.generate_image(
            prompt=prompt_config["prompt"],
            art_style=prompt_config["style"],
            image_prefix=prompt_config["prefix"],
            enhance_details=True,
            guidance_scale=8.0
        )
        
        if result['success']:
            print(f"✅ Generated: {result['results'][0]['filepath']}")
        else:
            print(f"❌ Failed: {result['error']}")


def statistics_example():
    """Show generator statistics"""
    print("\n=== Statistics Example ===")
    
    generator = GoogleImagenGenerator()
    
    # Generate a few images first
    test_prompts = [
        "A peaceful meadow with wildflowers",
        "A modern city skyline at night",
        "An ancient temple in a forest"
    ]
    
    for prompt in test_prompts:
        generator.generate_image(prompt, add_timestamp=False)
    
    # Show statistics
    stats = generator.get_stats()
    print(f"📊 Generation Statistics:")
    print(f"   Total requests: {stats['total_requests']}")
    print(f"   Total images: {stats['total_images']}")
    print(f"   Average generation time: {stats['avg_generation_time']:.2f}s")
    print(f"   History entries: {stats['history_count']}")


def main():
    """Run all examples"""
    print("🖼️  Google Imagen Ultra - Example Usage")
    print("=" * 50)
    
    try:
        # Run examples
        basic_example()
        style_variations_example()
        comprehensive_parameters_example()
        batch_generation_example()
        cinematic_example()
        portrait_example()
        creative_prompts_example()
        statistics_example()
        
        print("\n✅ All examples completed!")
        print("\n💡 Tips:")
        print("   • Check the 'generated_images' folder for outputs")
        print("   • Each image has a corresponding metadata JSON file")
        print("   • Adjust parameters in .env file for global defaults")
        print("   • Use different seeds for variation in similar prompts")
        
    except Exception as e:
        print(f"\n❌ Error running examples: {e}")
        print("💡 Make sure to:")
        print("   • Set up your .env file with Google Cloud credentials")
        print("   • Install required packages: pip install -r requirements.txt")
        print("   • Ensure your Google Cloud project has Imagen API enabled")


if __name__ == "__main__":
    main()