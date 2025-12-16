"""
Example: Compare visual strategies across multiple brands

This example demonstrates how to analyze and compare multiple brands
to identify competitive positioning and visual differentiation.
"""

import sys
import os
import json
from typing import List, Dict

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from brand_visual_agent import BrandVisualAnalysisAgent


def analyze_brand(brand_name: str, instagram_username: str, limit: int = 30) -> Dict:
    """Analyze a single brand and return summary."""
    print(f"\n{'='*60}")
    print(f"Analyzing: {brand_name}")
    print(f"{'='*60}")

    agent = BrandVisualAnalysisAgent(
        brand_name=brand_name,
        output_dir="../output"
    )

    # Run analysis
    agent.run_complete_analysis(
        platform="instagram",
        username=instagram_username,
        limit=limit
    )

    # Get summary
    summary = agent.get_summary()

    # Add patterns for comparison
    if agent.patterns:
        color_trends = agent.patterns.get("color_trends", {})
        summary["color_consistency"] = color_trends.get("color_consistency_score", 0)

        tone_dist = agent.patterns.get("tone_distribution", {})
        summary["tone_distribution"] = tone_dist.get("tone_distribution", {})

        composition = agent.patterns.get("composition_patterns", {})
        summary["orientation_dist"] = composition.get("orientation_distribution", {})

    return summary


def compare_brands(brands: List[Dict]):
    """Compare multiple brands."""
    print(f"\n{'='*60}")
    print("BRAND COMPARISON ANALYSIS")
    print(f"{'='*60}")

    summaries = []

    # Analyze each brand
    for brand in brands:
        summary = analyze_brand(
            brand_name=brand["name"],
            instagram_username=brand["instagram"],
            limit=brand.get("limit", 30)
        )
        summaries.append(summary)

    # Compare results
    print(f"\n{'='*60}")
    print("COMPARATIVE INSIGHTS")
    print(f"{'='*60}\n")

    for summary in summaries:
        print(f"\n{summary['brand']}:")
        print(f"  Images analyzed: {summary['images_analyzed']}")

        if 'top_colors' in summary:
            print(f"  Top colors: {', '.join(summary['top_colors'][:3])}")

        if 'color_consistency' in summary:
            print(f"  Color consistency: {summary['color_consistency']:.3f}")

        if 'dominant_tone' in summary:
            print(f"  Dominant tone: {summary['dominant_tone']}")

        if 'preferred_orientation' in summary:
            print(f"  Preferred orientation: {summary['preferred_orientation']}")

    # Save comparison report
    comparison_report = {
        "comparison_date": "2024",
        "brands": summaries
    }

    output_path = "../output/brand_comparison.json"
    with open(output_path, 'w') as f:
        json.dump(comparison_report, f, indent=2)

    print(f"\n✅ Comparison report saved to: {output_path}")


def main():
    """Run brand comparison analysis."""

    # Define brands to compare
    brands_to_analyze = [
        {
            "name": "Gucci",
            "instagram": "gucci",
            "limit": 30
        },
        {
            "name": "Louis Vuitton",
            "instagram": "louisvuitton",
            "limit": 30
        },
        {
            "name": "Prada",
            "instagram": "prada",
            "limit": 30
        }
    ]

    # Run comparison
    compare_brands(brands_to_analyze)

    print("\n📊 Key insights:")
    print("  - Compare color strategies across luxury brands")
    print("  - Identify unique visual positioning")
    print("  - Benchmark composition and tone preferences")
    print("  - Understand competitive differentiation")


if __name__ == "__main__":
    main()
