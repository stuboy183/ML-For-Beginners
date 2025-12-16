"""
Example: Analyze brand images from a local directory

This example shows how to analyze brand images you've already collected
and saved locally.
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from brand_visual_agent import BrandVisualAnalysisAgent


def main():
    """Analyze brand images from local directory."""

    # Configuration
    brand_name = "MyBrand"
    image_directory = "/path/to/brand/images"  # Change this to your directory

    print(f"Analyzing {brand_name} images from local directory")
    print("=" * 60)

    # Create agent
    agent = BrandVisualAnalysisAgent(
        brand_name=brand_name,
        output_dir="../output"
    )

    # Option 1: Run complete analysis
    report_path = agent.run_complete_analysis(
        platform="directory",
        directory=image_directory
    )

    # Option 2: Step-by-step for more control
    """
    # Collect images
    agent.collect_images(platform="directory", directory=image_directory)

    # Analyze all collected images
    agent.analyze_images()

    # Detect patterns
    patterns = agent.detect_patterns()

    # Generate report
    report_path = agent.generate_report()
    """

    # Print insights
    agent.print_insights()

    print(f"\n✅ Report saved to: {report_path}")


if __name__ == "__main__":
    main()
