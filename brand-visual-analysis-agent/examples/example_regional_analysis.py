"""
Example: Regional brand visual analysis

This example shows how to analyze and compare a brand's visual strategy
across different geographic regions to identify localization patterns.
"""

import sys
import os
import json
from typing import Dict, List

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from brand_visual_agent import BrandVisualAnalysisAgent


def analyze_regional_account(brand_name: str, region: str, instagram_username: str, limit: int = 30) -> Dict:
    """Analyze a regional brand account."""
    print(f"\n{'='*60}")
    print(f"Analyzing: {brand_name} - {region}")
    print(f"{'='*60}")

    agent = BrandVisualAnalysisAgent(
        brand_name=f"{brand_name}_{region}",
        output_dir="../output"
    )

    # Collect and analyze
    agent.run_complete_analysis(
        platform="instagram",
        username=instagram_username,
        limit=limit
    )

    summary = agent.get_summary()
    summary["region"] = region

    # Add detailed pattern data
    if agent.patterns:
        summary["patterns"] = {
            "color_trends": agent.patterns.get("color_trends", {}),
            "composition": agent.patterns.get("composition_patterns", {}),
            "tones": agent.patterns.get("tone_distribution", {})
        }

    return summary


def compare_regional_strategies(brand_name: str, regional_accounts: List[Dict]):
    """Compare brand strategy across regions."""
    print(f"\n{'#'*60}")
    print(f"# REGIONAL ANALYSIS: {brand_name}")
    print(f"{'#'*60}")

    regional_data = []

    # Analyze each regional account
    for account in regional_accounts:
        summary = analyze_regional_account(
            brand_name=brand_name,
            region=account["region"],
            instagram_username=account["instagram"],
            limit=account.get("limit", 30)
        )
        regional_data.append(summary)

    # Compare insights
    print(f"\n{'='*60}")
    print("REGIONAL COMPARISON INSIGHTS")
    print(f"{'='*60}\n")

    for data in regional_data:
        print(f"\n📍 {data['region'].upper()}:")
        print(f"   Images analyzed: {data['images_analyzed']}")

        if 'top_colors' in data:
            print(f"   Top colors: {', '.join(data['top_colors'][:3])}")

        if 'dominant_tone' in data:
            print(f"   Dominant tone: {data['dominant_tone']}")

        if 'dominant_temperature' in data:
            print(f"   Color temperature: {data['dominant_temperature']}")

        if 'preferred_orientation' in data:
            print(f"   Preferred orientation: {data['preferred_orientation']}")

    # Identify regional differences
    print(f"\n{'='*60}")
    print("KEY REGIONAL DIFFERENCES")
    print(f"{'='*60}\n")

    # Color strategy differences
    print("🎨 Color Strategy:")
    for data in regional_data:
        if 'patterns' in data:
            dominant_colors = data['patterns']['color_trends'].get('dominant_color_palette', [])[:3]
            if dominant_colors:
                colors = [c['color'] for c in dominant_colors]
                print(f"   {data['region']}: {', '.join(colors)}")

    # Tone differences
    print("\n🌈 Visual Tone:")
    for data in regional_data:
        tone = data.get('dominant_tone', 'N/A')
        temp = data.get('dominant_temperature', 'N/A')
        print(f"   {data['region']}: {tone} ({temp})")

    # Save regional comparison
    comparison_report = {
        "brand": brand_name,
        "analysis_type": "regional_comparison",
        "regions": regional_data
    }

    output_path = f"../output/{brand_name}_regional_comparison.json"
    with open(output_path, 'w') as f:
        json.dump(comparison_report, f, indent=2)

    print(f"\n✅ Regional comparison saved to: {output_path}")


def main():
    """Run regional analysis."""

    # Example: Luxury brand with different regional accounts
    brand_name = "Gucci"

    regional_accounts = [
        {
            "region": "Global",
            "instagram": "gucci",
            "limit": 30
        },
        {
            "region": "Japan",
            "instagram": "gucci_japan",  # If exists
            "limit": 30
        },
        {
            "region": "Korea",
            "instagram": "gucci_korea",  # If exists
            "limit": 30
        }
    ]

    # Run regional comparison
    # Note: Update Instagram usernames with actual regional accounts
    compare_regional_strategies(brand_name, regional_accounts)

    print("\n📊 Regional Analysis Insights:")
    print("  - Identify localization strategies")
    print("  - Compare color preferences by region")
    print("  - Understand cultural adaptation")
    print("  - Analyze regional engagement patterns")


if __name__ == "__main__":
    main()
