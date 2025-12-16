#!/usr/bin/env python3
"""
Quick Start Demo - Brand Visual Analysis Agent
This demo works with local images (no Instagram credentials needed)
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

print("=" * 70)
print("  BRAND VISUAL ANALYSIS AGENT - Quick Start Demo")
print("=" * 70)
print()

# Check if required packages are installed
print("Checking dependencies...")
missing_packages = []

try:
    import numpy
    print("✓ numpy")
except ImportError:
    missing_packages.append("numpy")
    print("✗ numpy - MISSING")

try:
    from PIL import Image
    print("✓ Pillow")
except ImportError:
    missing_packages.append("Pillow")
    print("✗ Pillow - MISSING")

try:
    from sklearn.cluster import KMeans
    print("✓ scikit-learn")
except ImportError:
    missing_packages.append("scikit-learn")
    print("✗ scikit-learn - MISSING")

try:
    import matplotlib
    print("✓ matplotlib")
except ImportError:
    missing_packages.append("matplotlib")
    print("✗ matplotlib - MISSING")

try:
    import seaborn
    print("✓ seaborn")
except ImportError:
    missing_packages.append("seaborn")
    print("✗ seaborn - MISSING")

try:
    import pandas
    print("✓ pandas")
except ImportError:
    missing_packages.append("pandas")
    print("✗ pandas - MISSING")

try:
    import requests
    print("✓ requests")
except ImportError:
    missing_packages.append("requests")
    print("✗ requests - MISSING")

print()

if missing_packages:
    print("⚠️  Missing required packages!")
    print()
    print("To install all dependencies, run:")
    print("  pip install -r requirements.txt")
    print()
    print("Or install just the core packages:")
    print(f"  pip install {' '.join(missing_packages)}")
    print()
    sys.exit(1)

print("✅ All core dependencies installed!")
print()

# Now import the agent
from brand_visual_agent import BrandVisualAnalysisAgent

print("=" * 70)
print("  DEMO OPTIONS")
print("=" * 70)
print()
print("Choose how you want to run the demo:")
print()
print("1. Analyze sample images from URL (recommended for first try)")
print("2. Analyze local directory of images")
print("3. Analyze Instagram account (requires instaloader)")
print()

choice = input("Enter your choice (1-3): ").strip()

if choice == "1":
    print()
    print("=" * 70)
    print("  DEMO: Analyzing Brand Images from URLs")
    print("=" * 70)
    print()

    # Sample luxury brand images (these are example URLs - replace with actual image URLs)
    sample_urls = [
        # Add some sample image URLs here
    ]

    if not sample_urls:
        print("For this demo, you need to provide some image URLs.")
        print()
        print("Try option 2 instead - analyzing local images:")
        print("  1. Create a folder with brand images")
        print("  2. Run this script again and choose option 2")
        print()
        sys.exit(0)

    agent = BrandVisualAnalysisAgent(brand_name="DemoTest")
    agent.collect_images(platform="url_list", urls=sample_urls)
    agent.analyze_images()
    agent.detect_patterns()
    report_path = agent.generate_report()
    agent.print_insights()

elif choice == "2":
    print()
    image_dir = input("Enter the path to your image directory: ").strip()

    if not os.path.exists(image_dir):
        print(f"❌ Directory not found: {image_dir}")
        sys.exit(1)

    brand_name = input("Enter brand name (e.g., 'Gucci'): ").strip() or "MyBrand"

    print()
    print("=" * 70)
    print(f"  Analyzing {brand_name} from local directory")
    print("=" * 70)
    print()

    agent = BrandVisualAnalysisAgent(brand_name=brand_name)
    report_path = agent.run_complete_analysis(
        platform="directory",
        directory=image_dir
    )

    print()
    agent.print_insights()

    print()
    print("=" * 70)
    print("  RESULTS")
    print("=" * 70)
    print(f"📊 Report saved to: {report_path}")
    print(f"📁 All files saved in: output/{brand_name.lower().replace(' ', '_')}/")
    print()

elif choice == "3":
    print()

    try:
        import instaloader
        print("✓ instaloader installed")
    except ImportError:
        print("❌ instaloader not installed")
        print()
        print("Install it with: pip install instaloader")
        sys.exit(1)

    username = input("Enter Instagram username to analyze (e.g., 'gucci'): ").strip()
    if not username:
        print("❌ Username required")
        sys.exit(1)

    try:
        limit = int(input("How many posts to analyze? (e.g., 20): ").strip() or "20")
    except ValueError:
        limit = 20

    brand_name = input(f"Enter brand name (default: {username}): ").strip() or username

    print()
    print("=" * 70)
    print(f"  Analyzing @{username} on Instagram")
    print("=" * 70)
    print()
    print("Note: This may take several minutes depending on the number of posts...")
    print()

    agent = BrandVisualAnalysisAgent(brand_name=brand_name)
    report_path = agent.run_complete_analysis(
        platform="instagram",
        username=username,
        limit=limit
    )

    print()
    agent.print_insights()

    print()
    print("=" * 70)
    print("  RESULTS")
    print("=" * 70)
    print(f"📊 Report saved to: {report_path}")
    print(f"📁 All files saved in: output/{brand_name.lower().replace(' ', '_')}/")
    print()

else:
    print("Invalid choice. Please run again and choose 1, 2, or 3.")
    sys.exit(1)

print()
print("=" * 70)
print("  NEXT STEPS")
print("=" * 70)
print()
print("1. Open the HTML report in your browser to see visualizations")
print("2. Check the JSON file for raw data")
print("3. Review the visualizations folder for individual charts")
print()
print("For more examples, see the 'examples/' directory:")
print("  - example_instagram_analysis.py")
print("  - example_brand_comparison.py")
print("  - example_regional_analysis.py")
print()
print("For full documentation, see:")
print("  - README.md - Overview")
print("  - USAGE_GUIDE.md - Detailed usage")
print("  - ARCHITECTURE.md - Technical details")
print()
print("=" * 70)
