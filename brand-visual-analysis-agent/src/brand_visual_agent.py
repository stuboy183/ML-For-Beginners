"""
Brand Visual Analysis Agent
Main orchestration agent for brand visual strategy analysis.
"""

from typing import List, Dict, Optional
from pathlib import Path
import json

from image_collector import ImageCollector
from visual_analyzer import VisualAnalyzer
from pattern_detector import PatternDetector
from report_generator import ReportGenerator


class BrandVisualAnalysisAgent:
    """
    Main agent for analyzing brand visual strategy across social platforms.

    This agent orchestrates the entire analysis pipeline:
    1. Collect images from social platforms
    2. Analyze visual elements (colors, composition, etc.)
    3. Detect patterns and trends
    4. Generate comprehensive reports
    """

    def __init__(self, brand_name: str, output_dir: str = "output"):
        """
        Initialize the Brand Visual Analysis Agent.

        Args:
            brand_name: Name of the brand to analyze
            output_dir: Base directory for output files
        """
        self.brand_name = brand_name
        self.output_dir = output_dir

        # Initialize components
        self.collector = ImageCollector(brand_name, output_dir)
        self.analyzer = VisualAnalyzer()
        self.pattern_detector = PatternDetector()
        self.report_generator = ReportGenerator(brand_name, output_dir)

        # Storage
        self.metadata = []
        self.analysis_results = []
        self.patterns = {}

        print(f"Initialized Brand Visual Analysis Agent for: {brand_name}")

    def collect_images(self, platform: str = "instagram", **kwargs) -> int:
        """
        Collect images from specified platform.

        Args:
            platform: Platform to collect from ('instagram', 'url_list', 'directory')
            **kwargs: Platform-specific parameters
                - For Instagram: username (str), limit (int)
                - For URL list: urls (List[str])
                - For directory: directory (str)

        Returns:
            Number of images collected
        """
        print(f"\n{'='*60}")
        print(f"STEP 1: Collecting images from {platform}")
        print(f"{'='*60}")

        if platform == "instagram":
            username = kwargs.get("username", self.brand_name.lower())
            limit = kwargs.get("limit", 50)
            collected = self.collector.collect_from_instagram(username, limit)

        elif platform == "url_list":
            urls = kwargs.get("urls", [])
            collected = self.collector.collect_from_url_list(urls, platform)

        elif platform == "directory":
            directory = kwargs.get("directory", "")
            collected = self.collector.collect_from_directory(directory, platform)

        else:
            print(f"Unknown platform: {platform}")
            return 0

        self.metadata.extend(collected)
        self.collector.save_metadata()

        print(f"\nCollected {len(collected)} images from {platform}")
        return len(collected)

    def analyze_images(self, image_paths: Optional[List[str]] = None) -> int:
        """
        Analyze visual elements of collected images.

        Args:
            image_paths: Optional list of specific image paths to analyze.
                        If None, analyzes all collected images.

        Returns:
            Number of images analyzed
        """
        print(f"\n{'='*60}")
        print(f"STEP 2: Analyzing visual elements")
        print(f"{'='*60}")

        if image_paths is None:
            # Analyze all collected images
            image_paths = [item["filename"] for item in self.metadata if "filename" in item]

        total = len(image_paths)
        for idx, path in enumerate(image_paths, 1):
            print(f"Analyzing {idx}/{total}: {Path(path).name}")
            analysis = self.analyzer.analyze_image(path)
            if analysis:
                self.analysis_results.append(analysis)

        print(f"\nAnalyzed {len(self.analysis_results)} images")
        return len(self.analysis_results)

    def detect_patterns(self) -> Dict:
        """
        Detect patterns and trends across analyzed images.

        Returns:
            Dictionary containing detected patterns
        """
        print(f"\n{'='*60}")
        print(f"STEP 3: Detecting patterns and trends")
        print(f"{'='*60}")

        self.patterns = self.pattern_detector.detect_patterns(
            self.analysis_results,
            self.metadata
        )

        print("\nPattern detection complete!")
        print(f"  - Color trends: {len(self.patterns.get('color_trends', {}))} metrics")
        print(f"  - Composition patterns: {len(self.patterns.get('composition_patterns', {}))} metrics")
        print(f"  - Temporal trends: Available")
        print(f"  - Seasonal patterns: {len(self.patterns.get('seasonal_patterns', {}))} seasons")

        return self.patterns

    def generate_report(self, output_path: Optional[str] = None) -> str:
        """
        Generate comprehensive analysis report.

        Args:
            output_path: Optional custom path for the report.
                        If None, uses default path in output directory.

        Returns:
            Path to generated report
        """
        print(f"\n{'='*60}")
        print(f"STEP 4: Generating report")
        print(f"{'='*60}")

        # Generate HTML report
        report_path = self.report_generator.generate_report(
            self.patterns,
            self.analysis_results,
            self.metadata
        )

        # Also save JSON data
        self.report_generator.save_json_report(
            self.patterns,
            self.analysis_results,
            self.metadata
        )

        print(f"\n{'='*60}")
        print(f"Analysis Complete!")
        print(f"{'='*60}")
        print(f"HTML Report: {report_path}")
        print(f"Data saved in: {self.output_dir}")

        return report_path

    def run_complete_analysis(self, platform: str = "instagram", **kwargs) -> str:
        """
        Run the complete analysis pipeline.

        Args:
            platform: Platform to collect from
            **kwargs: Platform-specific parameters

        Returns:
            Path to generated report
        """
        print(f"\n{'#'*60}")
        print(f"# Brand Visual Analysis Agent")
        print(f"# Brand: {self.brand_name}")
        print(f"# Platform: {platform}")
        print(f"{'#'*60}")

        # Step 1: Collect images
        num_collected = self.collect_images(platform, **kwargs)
        if num_collected == 0:
            print("No images collected. Aborting analysis.")
            return ""

        # Step 2: Analyze images
        num_analyzed = self.analyze_images()
        if num_analyzed == 0:
            print("No images analyzed. Aborting.")
            return ""

        # Step 3: Detect patterns
        self.detect_patterns()

        # Step 4: Generate report
        report_path = self.generate_report()

        return report_path

    def get_summary(self) -> Dict:
        """
        Get a summary of the analysis.

        Returns:
            Dictionary with summary statistics
        """
        summary = {
            "brand": self.brand_name,
            "images_collected": len(self.metadata),
            "images_analyzed": len(self.analysis_results),
            "platforms": list(set(m.get("platform", "unknown") for m in self.metadata)),
        }

        if self.patterns:
            # Add key insights
            color_trends = self.patterns.get("color_trends", {})
            if color_trends:
                dominant_colors = color_trends.get("dominant_color_palette", [])
                summary["top_colors"] = [c["color"] for c in dominant_colors[:3]]

            composition = self.patterns.get("composition_patterns", {})
            if composition:
                summary["preferred_orientation"] = composition.get("preferred_orientation")

            tone_dist = self.patterns.get("tone_distribution", {})
            if tone_dist:
                summary["dominant_tone"] = tone_dist.get("dominant_tone")
                summary["dominant_temperature"] = tone_dist.get("dominant_temperature")

        return summary

    def save_state(self, filepath: str):
        """Save the current state of the agent."""
        state = {
            "brand_name": self.brand_name,
            "metadata": self.metadata,
            "analysis_results": self.analysis_results,
            "patterns": self.patterns
        }

        with open(filepath, 'w') as f:
            json.dump(state, f, indent=2)

        print(f"State saved to: {filepath}")

    def load_state(self, filepath: str):
        """Load a previously saved state."""
        with open(filepath, 'r') as f:
            state = json.load(f)

        self.brand_name = state["brand_name"]
        self.metadata = state["metadata"]
        self.analysis_results = state["analysis_results"]
        self.patterns = state["patterns"]

        print(f"State loaded from: {filepath}")

    def print_insights(self):
        """Print key insights to console."""
        if not self.patterns:
            print("No patterns detected yet. Run analysis first.")
            return

        print(f"\n{'='*60}")
        print(f"KEY INSIGHTS FOR {self.brand_name.upper()}")
        print(f"{'='*60}")

        # Color insights
        color_trends = self.patterns.get("color_trends", {})
        if color_trends:
            print("\n🎨 COLOR STRATEGY:")
            dominant_colors = color_trends.get("dominant_color_palette", [])[:5]
            for i, color_info in enumerate(dominant_colors, 1):
                print(f"  {i}. {color_info['color'].upper()}: {color_info['count']} occurrences")

        # Composition insights
        composition = self.patterns.get("composition_patterns", {})
        if composition:
            print("\n📐 COMPOSITION STRATEGY:")
            print(f"  Preferred orientation: {composition.get('preferred_orientation', 'N/A')}")
            print(f"  Visual balance: {composition.get('average_balance', 'N/A')}")

        # Tone insights
        tone_dist = self.patterns.get("tone_distribution", {})
        if tone_dist:
            print("\n🌈 VISUAL TONE:")
            print(f"  Dominant tone: {tone_dist.get('dominant_tone', 'N/A')}")
            print(f"  Color temperature: {tone_dist.get('dominant_temperature', 'N/A')}")

        # Engagement insights
        engagement = self.patterns.get("engagement_correlation", {})
        if engagement and "error" not in engagement:
            print("\n📊 ENGAGEMENT INSIGHTS:")
            best_color = engagement.get("best_performing_color")
            if best_color:
                print(f"  Best color: {best_color[0]} (avg {best_color[1]:.0f} likes)")
            best_tone = engagement.get("best_performing_tone")
            if best_tone:
                print(f"  Best tone: {best_tone[0]} (avg {best_tone[1]:.0f} likes)")

        # Seasonal insights
        seasonal = self.patterns.get("seasonal_patterns", {})
        if seasonal:
            print("\n📅 SEASONAL PATTERNS:")
            for season, data in seasonal.items():
                print(f"  {season.capitalize()}: {data.get('post_count', 0)} posts")

        print(f"\n{'='*60}\n")


def main():
    """Example usage of the Brand Visual Analysis Agent."""
    # Initialize agent
    agent = BrandVisualAnalysisAgent(brand_name="Gucci")

    # Option 1: Run complete analysis from Instagram
    # report_path = agent.run_complete_analysis(
    #     platform="instagram",
    #     username="gucci",
    #     limit=50
    # )

    # Option 2: Run analysis from local directory
    # report_path = agent.run_complete_analysis(
    #     platform="directory",
    #     directory="/path/to/brand/images"
    # )

    # Option 3: Step-by-step analysis
    # agent.collect_images(platform="instagram", username="gucci", limit=30)
    # agent.analyze_images()
    # agent.detect_patterns()
    # agent.generate_report()

    # Print insights
    # agent.print_insights()

    # Get summary
    # summary = agent.get_summary()
    # print(json.dumps(summary, indent=2))

    print("Brand Visual Analysis Agent ready!")
    print("See examples/ directory for usage examples.")


if __name__ == "__main__":
    main()
