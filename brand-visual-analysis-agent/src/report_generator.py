"""
Report Generator Module
Generates comprehensive reports and visualizations for brand visual analysis.
"""

import os
from typing import List, Dict
from pathlib import Path
import json
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import numpy as np


class ReportGenerator:
    """Generates reports and visualizations for brand analysis."""

    def __init__(self, brand_name: str, output_dir: str = "output"):
        """
        Initialize the ReportGenerator.

        Args:
            brand_name: Name of the brand
            output_dir: Directory for output files
        """
        self.brand_name = brand_name
        self.output_dir = Path(output_dir) / brand_name.lower().replace(" ", "_")
        self.output_dir.mkdir(parents=True, exist_ok=True)

        # Set style
        sns.set_style("whitegrid")
        plt.rcParams['figure.figsize'] = (12, 6)

    def generate_report(self, patterns: Dict, analysis_results: List[Dict], metadata: List[Dict]) -> str:
        """
        Generate comprehensive HTML report.

        Args:
            patterns: Pattern detection results
            analysis_results: Visual analysis results
            metadata: Image metadata

        Returns:
            Path to generated report
        """
        report_path = self.output_dir / f"{self.brand_name}_analysis_report.html"

        # Generate visualizations
        vis_paths = self.generate_visualizations(patterns, analysis_results)

        # Create HTML report
        html = self._create_html_report(patterns, analysis_results, metadata, vis_paths)

        with open(report_path, 'w') as f:
            f.write(html)

        print(f"Report generated: {report_path}")
        return str(report_path)

    def generate_visualizations(self, patterns: Dict, analysis_results: List[Dict]) -> Dict[str, str]:
        """
        Generate all visualizations.

        Args:
            patterns: Pattern detection results
            analysis_results: Visual analysis results

        Returns:
            Dictionary mapping visualization names to file paths
        """
        vis_dir = self.output_dir / "visualizations"
        vis_dir.mkdir(exist_ok=True)

        vis_paths = {}

        # Color palette visualization
        if "color_trends" in patterns:
            path = self._plot_color_palette(patterns["color_trends"], vis_dir)
            vis_paths["color_palette"] = path

        # Composition distribution
        if "composition_patterns" in patterns:
            path = self._plot_composition_distribution(patterns["composition_patterns"], vis_dir)
            vis_paths["composition"] = path

        # Tone distribution
        if "tone_distribution" in patterns:
            path = self._plot_tone_distribution(patterns["tone_distribution"], vis_dir)
            vis_paths["tones"] = path

        # Temporal trends
        if "temporal_trends" in patterns:
            path = self._plot_temporal_trends(patterns["temporal_trends"], vis_dir)
            vis_paths["temporal"] = path

        # Engagement correlation
        if "engagement_correlation" in patterns and "error" not in patterns["engagement_correlation"]:
            path = self._plot_engagement_correlation(patterns["engagement_correlation"], vis_dir)
            vis_paths["engagement"] = path

        # Seasonal patterns
        if "seasonal_patterns" in patterns:
            path = self._plot_seasonal_patterns(patterns["seasonal_patterns"], vis_dir)
            vis_paths["seasonal"] = path

        return vis_paths

    def _plot_color_palette(self, color_trends: Dict, output_dir: Path) -> str:
        """Plot dominant color palette."""
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

        # Color frequency bar chart
        colors = [item["color"] for item in color_trends["dominant_color_palette"]]
        counts = [item["count"] for item in color_trends["dominant_color_palette"]]

        ax1.barh(colors, counts, color=sns.color_palette("husl", len(colors)))
        ax1.set_xlabel("Frequency")
        ax1.set_title(f"{self.brand_name} - Dominant Color Palette")
        ax1.invert_yaxis()

        # Color timeline if available
        if "color_timeline" in color_trends and color_trends["color_timeline"]:
            timeline = color_trends["color_timeline"]
            timestamps = [item["timestamp"] for item in timeline]
            dominant_colors = [item["dominant_color"] for item in timeline]

            # Create color-coded scatter plot
            color_map = {color: i for i, color in enumerate(set(dominant_colors))}
            y_values = [color_map[c] for c in dominant_colors]

            ax2.scatter(range(len(timestamps)), y_values, c=y_values, cmap='tab10', s=100)
            ax2.set_xlabel("Post Index (chronological)")
            ax2.set_ylabel("Dominant Color")
            ax2.set_title("Color Evolution Over Time")
            ax2.set_yticks(list(color_map.values()))
            ax2.set_yticklabels(list(color_map.keys()))
        else:
            ax2.text(0.5, 0.5, "No timeline data available", ha='center', va='center')
            ax2.axis('off')

        plt.tight_layout()
        path = output_dir / "color_palette.png"
        plt.savefig(path, dpi=150, bbox_inches='tight')
        plt.close()

        return str(path)

    def _plot_composition_distribution(self, composition: Dict, output_dir: Path) -> str:
        """Plot composition patterns."""
        fig, axes = plt.subplots(2, 2, figsize=(12, 10))

        # Orientation distribution
        if "orientation_distribution" in composition:
            orientations = list(composition["orientation_distribution"].keys())
            counts = list(composition["orientation_distribution"].values())
            axes[0, 0].pie(counts, labels=orientations, autopct='%1.1f%%', startangle=90)
            axes[0, 0].set_title("Orientation Distribution")

        # Balance distribution
        if "balance_distribution" in composition:
            balances = list(composition["balance_distribution"].keys())
            counts = list(composition["balance_distribution"].values())
            axes[0, 1].bar(balances, counts, color=sns.color_palette("pastel"))
            axes[0, 1].set_title("Balance Distribution")
            axes[0, 1].set_ylabel("Count")
            axes[0, 1].tick_params(axis='x', rotation=45)

        # Complexity distribution
        if "complexity_distribution" in composition:
            complexities = list(composition["complexity_distribution"].keys())
            counts = list(composition["complexity_distribution"].values())
            axes[1, 0].bar(complexities, counts, color=sns.color_palette("muted"))
            axes[1, 0].set_title("Visual Complexity Distribution")
            axes[1, 0].set_ylabel("Count")

        # Focal region distribution
        if "focal_region_distribution" in composition:
            regions = list(composition["focal_region_distribution"].keys())
            counts = list(composition["focal_region_distribution"].values())

            # Create a 3x3 grid representing regions
            grid = np.zeros((3, 3))
            region_map = {
                "top_left": (0, 0), "top_center": (0, 1), "top_right": (0, 2),
                "center_left": (1, 0), "center": (1, 1), "center_right": (1, 2),
                "bottom_left": (2, 0), "bottom_center": (2, 1), "bottom_right": (2, 2)
            }

            for region, count in zip(regions, counts):
                if region in region_map:
                    i, j = region_map[region]
                    grid[i, j] = count

            im = axes[1, 1].imshow(grid, cmap='YlOrRd', aspect='auto')
            axes[1, 1].set_title("Focal Region Heatmap")
            axes[1, 1].set_xticks([0, 1, 2])
            axes[1, 1].set_yticks([0, 1, 2])
            axes[1, 1].set_xticklabels(['Left', 'Center', 'Right'])
            axes[1, 1].set_yticklabels(['Top', 'Center', 'Bottom'])
            plt.colorbar(im, ax=axes[1, 1])

        plt.suptitle(f"{self.brand_name} - Composition Patterns", fontsize=14, y=1.00)
        plt.tight_layout()
        path = output_dir / "composition_patterns.png"
        plt.savefig(path, dpi=150, bbox_inches='tight')
        plt.close()

        return str(path)

    def _plot_tone_distribution(self, tone_dist: Dict, output_dir: Path) -> str:
        """Plot tone and temperature distribution."""
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

        # Tone distribution
        if "tone_distribution" in tone_dist:
            tones = list(tone_dist["tone_distribution"].keys())
            counts = list(tone_dist["tone_distribution"].values())
            ax1.barh(tones, counts, color=sns.color_palette("coolwarm", len(tones)))
            ax1.set_xlabel("Frequency")
            ax1.set_title("Visual Tone Distribution")
            ax1.invert_yaxis()

        # Temperature distribution
        if "temperature_distribution" in tone_dist:
            temps = list(tone_dist["temperature_distribution"].keys())
            counts = list(tone_dist["temperature_distribution"].values())
            colors = {'warm': '#FF6B6B', 'cool': '#4ECDC4', 'neutral': '#95E1D3'}
            bar_colors = [colors.get(t, '#999999') for t in temps]
            ax2.bar(temps, counts, color=bar_colors)
            ax2.set_ylabel("Frequency")
            ax2.set_title("Color Temperature Distribution")

        plt.suptitle(f"{self.brand_name} - Tone Analysis", fontsize=14)
        plt.tight_layout()
        path = output_dir / "tone_distribution.png"
        plt.savefig(path, dpi=150, bbox_inches='tight')
        plt.close()

        return str(path)

    def _plot_temporal_trends(self, temporal: Dict, output_dir: Path) -> str:
        """Plot temporal trends."""
        if "timeline" not in temporal or not temporal["timeline"]:
            return ""

        timeline = temporal["timeline"]

        fig, axes = plt.subplots(2, 1, figsize=(14, 8))

        # Brightness over time
        indices = range(len(timeline))
        brightness = [item["brightness"] for item in timeline]
        axes[0].plot(indices, brightness, marker='o', linewidth=2, markersize=4)
        axes[0].set_ylabel("Brightness")
        axes[0].set_title("Brightness Trend Over Time")
        axes[0].grid(True, alpha=0.3)

        # Contrast over time
        contrast = [item.get("contrast", 0) for item in timeline]
        axes[1].plot(indices, contrast, marker='s', linewidth=2, markersize=4, color='coral')
        axes[1].set_xlabel("Post Index (chronological)")
        axes[1].set_ylabel("Contrast")
        axes[1].set_title("Contrast Trend Over Time")
        axes[1].grid(True, alpha=0.3)

        plt.suptitle(f"{self.brand_name} - Temporal Trends", fontsize=14)
        plt.tight_layout()
        path = output_dir / "temporal_trends.png"
        plt.savefig(path, dpi=150, bbox_inches='tight')
        plt.close()

        return str(path)

    def _plot_engagement_correlation(self, engagement: Dict, output_dir: Path) -> str:
        """Plot engagement correlation."""
        fig, axes = plt.subplots(1, 3, figsize=(15, 4))

        # Color engagement
        if "color_engagement" in engagement and engagement["color_engagement"]:
            colors = list(engagement["color_engagement"].keys())
            values = list(engagement["color_engagement"].values())
            axes[0].barh(colors, values, color=sns.color_palette("Set2", len(colors)))
            axes[0].set_xlabel("Average Likes")
            axes[0].set_title("Engagement by Color")
            axes[0].invert_yaxis()

        # Tone engagement
        if "tone_engagement" in engagement and engagement["tone_engagement"]:
            tones = list(engagement["tone_engagement"].keys())
            values = list(engagement["tone_engagement"].values())
            axes[1].bar(tones, values, color=sns.color_palette("Set3", len(tones)))
            axes[1].set_ylabel("Average Likes")
            axes[1].set_title("Engagement by Tone")
            axes[1].tick_params(axis='x', rotation=45)

        # Orientation engagement
        if "orientation_engagement" in engagement and engagement["orientation_engagement"]:
            orientations = list(engagement["orientation_engagement"].keys())
            values = list(engagement["orientation_engagement"].values())
            axes[2].bar(orientations, values, color=sns.color_palette("pastel"))
            axes[2].set_ylabel("Average Likes")
            axes[2].set_title("Engagement by Orientation")

        plt.suptitle(f"{self.brand_name} - Engagement Correlation", fontsize=14)
        plt.tight_layout()
        path = output_dir / "engagement_correlation.png"
        plt.savefig(path, dpi=150, bbox_inches='tight')
        plt.close()

        return str(path)

    def _plot_seasonal_patterns(self, seasonal: Dict, output_dir: Path) -> str:
        """Plot seasonal patterns."""
        if not seasonal:
            return ""

        seasons = list(seasonal.keys())
        post_counts = [seasonal[s]["post_count"] for s in seasons]
        avg_brightness = [seasonal[s].get("avg_brightness", 0) for s in seasons]

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

        # Post count by season
        season_colors = {'winter': '#85C1E2', 'spring': '#99D98C', 'summer': '#F4A261', 'fall': '#E76F51'}
        bar_colors = [season_colors.get(s, '#999999') for s in seasons]
        ax1.bar(seasons, post_counts, color=bar_colors)
        ax1.set_ylabel("Number of Posts")
        ax1.set_title("Content Volume by Season")

        # Average brightness by season
        ax2.bar(seasons, avg_brightness, color=bar_colors, alpha=0.7)
        ax2.set_ylabel("Average Brightness")
        ax2.set_title("Brightness by Season")

        plt.suptitle(f"{self.brand_name} - Seasonal Patterns", fontsize=14)
        plt.tight_layout()
        path = output_dir / "seasonal_patterns.png"
        plt.savefig(path, dpi=150, bbox_inches='tight')
        plt.close()

        return str(path)

    def _create_html_report(self, patterns: Dict, analysis_results: List[Dict],
                           metadata: List[Dict], vis_paths: Dict[str, str]) -> str:
        """Create HTML report content."""
        html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>{self.brand_name} - Visual Strategy Analysis Report</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
        }}
        h1 {{
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
        }}
        h2 {{
            color: #34495e;
            margin-top: 30px;
            border-left: 4px solid #3498db;
            padding-left: 15px;
        }}
        .section {{
            background: white;
            padding: 20px;
            margin: 20px 0;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        .metric {{
            display: inline-block;
            margin: 10px 20px 10px 0;
            padding: 10px 15px;
            background: #ecf0f1;
            border-radius: 5px;
        }}
        .metric-label {{
            font-weight: bold;
            color: #7f8c8d;
            font-size: 0.9em;
        }}
        .metric-value {{
            font-size: 1.3em;
            color: #2c3e50;
            margin-top: 5px;
        }}
        img {{
            max-width: 100%;
            height: auto;
            margin: 20px 0;
            border-radius: 5px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }}
        .insight {{
            background: #e8f4f8;
            border-left: 4px solid #3498db;
            padding: 15px;
            margin: 15px 0;
            border-radius: 4px;
        }}
        .insight-title {{
            font-weight: bold;
            color: #2980b9;
            margin-bottom: 8px;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 15px 0;
        }}
        th, td {{
            padding: 12px;
            text-align: left;
            border-bottom: 1px solid #ddd;
        }}
        th {{
            background-color: #3498db;
            color: white;
        }}
        tr:hover {{
            background-color: #f5f5f5;
        }}
    </style>
</head>
<body>
    <h1>{self.brand_name} - Visual Strategy Analysis Report</h1>
    <p style="color: #7f8c8d;">Generated on {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</p>

    <div class="section">
        <h2>Executive Summary</h2>
        <div class="metric">
            <div class="metric-label">Total Images Analyzed</div>
            <div class="metric-value">{len(analysis_results)}</div>
        </div>
        <div class="metric">
            <div class="metric-label">Platforms</div>
            <div class="metric-value">{len(set(m.get('platform', 'unknown') for m in metadata))}</div>
        </div>
        <div class="metric">
            <div class="metric-label">Color Diversity Score</div>
            <div class="metric-value">{patterns.get('color_trends', {}).get('color_diversity', 'N/A')}</div>
        </div>
    </div>

    {self._generate_color_section(patterns.get('color_trends', {}), vis_paths)}
    {self._generate_composition_section(patterns.get('composition_patterns', {}), vis_paths)}
    {self._generate_tone_section(patterns.get('tone_distribution', {}), vis_paths)}
    {self._generate_temporal_section(patterns.get('temporal_trends', {}), vis_paths)}
    {self._generate_engagement_section(patterns.get('engagement_correlation', {}), vis_paths)}
    {self._generate_seasonal_section(patterns.get('seasonal_patterns', {}), vis_paths)}

</body>
</html>
        """
        return html

    def _generate_color_section(self, color_trends: Dict, vis_paths: Dict) -> str:
        """Generate HTML for color trends section."""
        if not color_trends:
            return ""

        dominant_colors = color_trends.get("dominant_color_palette", [])[:5]

        html = """
    <div class="section">
        <h2>Color Strategy Analysis</h2>
        """

        if "color_palette" in vis_paths:
            html += f'<img src="{Path(vis_paths["color_palette"]).name}" alt="Color Palette">'

        html += """
        <div class="insight">
            <div class="insight-title">Key Color Insights</div>
            <ul>
        """

        for i, color_info in enumerate(dominant_colors[:3], 1):
            html += f'<li>#{i} Color: <strong>{color_info["color"]}</strong> ({color_info["count"]} occurrences)</li>'

        consistency = color_trends.get("color_consistency_score", 0)
        if consistency > 0.3:
            html += "<li>The brand shows <strong>high color consistency</strong> across posts.</li>"
        elif consistency > 0.15:
            html += "<li>The brand shows <strong>moderate color variety</strong> with some recurring themes.</li>"
        else:
            html += "<li>The brand uses a <strong>diverse color palette</strong> across different posts.</li>"

        html += """
            </ul>
        </div>
    </div>
        """
        return html

    def _generate_composition_section(self, composition: Dict, vis_paths: Dict) -> str:
        """Generate HTML for composition section."""
        if not composition:
            return ""

        html = """
    <div class="section">
        <h2>Composition & Layout Patterns</h2>
        """

        if "composition" in vis_paths:
            html += f'<img src="{Path(vis_paths["composition"]).name}" alt="Composition Patterns">'

        preferred_orientation = composition.get("preferred_orientation", "unknown")
        html += f"""
        <div class="insight">
            <div class="insight-title">Composition Insights</div>
            <ul>
                <li>Preferred orientation: <strong>{preferred_orientation}</strong></li>
                <li>Visual balance: <strong>{composition.get("average_balance", "unknown")}</strong></li>
            </ul>
        </div>
    </div>
        """
        return html

    def _generate_tone_section(self, tone_dist: Dict, vis_paths: Dict) -> str:
        """Generate HTML for tone section."""
        if not tone_dist:
            return ""

        html = """
    <div class="section">
        <h2>Visual Tone & Temperature</h2>
        """

        if "tones" in vis_paths:
            html += f'<img src="{Path(vis_paths["tones"]).name}" alt="Tone Distribution">'

        dominant_tone = tone_dist.get("dominant_tone", "unknown")
        dominant_temp = tone_dist.get("dominant_temperature", "unknown")

        html += f"""
        <div class="insight">
            <div class="insight-title">Tone Insights</div>
            <ul>
                <li>Dominant visual tone: <strong>{dominant_tone}</strong></li>
                <li>Dominant temperature: <strong>{dominant_temp}</strong></li>
            </ul>
        </div>
    </div>
        """
        return html

    def _generate_temporal_section(self, temporal: Dict, vis_paths: Dict) -> str:
        """Generate HTML for temporal trends section."""
        if not temporal or "error" in temporal:
            return ""

        html = """
    <div class="section">
        <h2>Temporal Trends</h2>
        """

        if "temporal" in vis_paths:
            html += f'<img src="{Path(vis_paths["temporal"]).name}" alt="Temporal Trends">'

        brightness_trend = temporal.get("brightness_trend", "stable")
        html += f"""
        <div class="insight">
            <div class="insight-title">Evolution Insights</div>
            <ul>
                <li>Brightness trend: <strong>{brightness_trend}</strong></li>
                <li>Total posts analyzed: <strong>{temporal.get("total_posts", 0)}</strong></li>
            </ul>
        </div>
    </div>
        """
        return html

    def _generate_engagement_section(self, engagement: Dict, vis_paths: Dict) -> str:
        """Generate HTML for engagement correlation section."""
        if not engagement or "error" in engagement:
            return ""

        html = """
    <div class="section">
        <h2>Engagement Correlation</h2>
        """

        if "engagement" in vis_paths:
            html += f'<img src="{Path(vis_paths["engagement"]).name}" alt="Engagement Correlation">'

        best_color = engagement.get("best_performing_color")
        best_tone = engagement.get("best_performing_tone")

        html += """
        <div class="insight">
            <div class="insight-title">Performance Insights</div>
            <ul>
        """

        if best_color:
            html += f'<li>Best performing color: <strong>{best_color[0]}</strong> (avg {best_color[1]:.0f} likes)</li>'

        if best_tone:
            html += f'<li>Best performing tone: <strong>{best_tone[0]}</strong> (avg {best_tone[1]:.0f} likes)</li>'

        html += """
            </ul>
        </div>
    </div>
        """
        return html

    def _generate_seasonal_section(self, seasonal: Dict, vis_paths: Dict) -> str:
        """Generate HTML for seasonal patterns section."""
        if not seasonal:
            return ""

        html = """
    <div class="section">
        <h2>Seasonal Patterns</h2>
        """

        if "seasonal" in vis_paths:
            html += f'<img src="{Path(vis_paths["seasonal"]).name}" alt="Seasonal Patterns">'

        html += """
        <table>
            <tr>
                <th>Season</th>
                <th>Posts</th>
                <th>Avg Brightness</th>
                <th>Top Colors</th>
            </tr>
        """

        for season, data in seasonal.items():
            top_colors = ", ".join(list(data.get("dominant_colors", {}).keys())[:3])
            html += f"""
            <tr>
                <td>{season.capitalize()}</td>
                <td>{data.get("post_count", 0)}</td>
                <td>{data.get("avg_brightness", "N/A")}</td>
                <td>{top_colors}</td>
            </tr>
            """

        html += """
        </table>
    </div>
        """
        return html

    def save_json_report(self, patterns: Dict, analysis_results: List[Dict], metadata: List[Dict]):
        """Save a JSON version of the report."""
        report_data = {
            "brand": self.brand_name,
            "generated_at": datetime.now().isoformat(),
            "summary": {
                "total_images": len(analysis_results),
                "platforms": list(set(m.get('platform', 'unknown') for m in metadata))
            },
            "patterns": patterns,
            "analysis_results": analysis_results,
            "metadata": metadata
        }

        json_path = self.output_dir / f"{self.brand_name}_analysis_data.json"
        with open(json_path, 'w') as f:
            json.dump(report_data, f, indent=2)

        print(f"JSON report saved: {json_path}")
