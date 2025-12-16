"""
Example: Analyze a brand's Instagram visual strategy

This example demonstrates how to:
1. Collect images from an Instagram account
2. Analyze visual elements
3. Detect patterns and trends
4. Generate a comprehensive report
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from brand_visual_agent import BrandVisualAnalysisAgent


def main():
    """Run Instagram brand analysis."""

    # Initialize the agent for a specific brand
    brand_name = "Gucci"
    instagram_username = "gucci"

    print(f"Starting visual analysis for {brand_name}")
    print("=" * 60)

    # Create agent instance
    agent = BrandVisualAnalysisAgent(
        brand_name=brand_name,
        output_dir="../output"
    )

    # Run complete analysis pipeline
    report_path = agent.run_complete_analysis(
        platform="instagram",
        username=instagram_username,
        limit=50  # Analyze last 50 posts
    )

    # Print insights to console
    agent.print_insights()

    # Get summary
    summary = agent.get_summary()
    print("\nSummary:")
    print(f"  Brand: {summary['brand']}")
    print(f"  Images analyzed: {summary['images_analyzed']}")
    print(f"  Platforms: {', '.join(summary['platforms'])}")

    if 'top_colors' in summary:
        print(f"  Top colors: {', '.join(summary['top_colors'])}")

    if 'preferred_orientation' in summary:
        print(f"  Preferred orientation: {summary['preferred_orientation']}")

    print(f"\n✅ Analysis complete! Report saved to: {report_path}")
    print("\nNext steps:")
    print("  1. Open the HTML report to see detailed visualizations")
    print("  2. Review the JSON data file for programmatic access")
    print("  3. Compare with competitor brands for benchmarking")


if __name__ == "__main__":
    main()
