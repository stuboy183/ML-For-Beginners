"""
Pattern Detector Module
Detects patterns, trends, and visual strategies across brand images.
"""

from typing import List, Dict, Tuple
from collections import Counter, defaultdict
from datetime import datetime
import numpy as np
import pandas as pd


class PatternDetector:
    """Detects patterns and trends in brand visual strategy."""

    def __init__(self):
        """Initialize the PatternDetector."""
        self.patterns = {}

    def detect_patterns(self, analysis_results: List[Dict], metadata: List[Dict]) -> Dict:
        """
        Detect patterns across all analyzed images.

        Args:
            analysis_results: List of visual analysis results
            metadata: List of image metadata

        Returns:
            Dictionary containing detected patterns
        """
        # Combine analysis with metadata
        combined_data = self._combine_data(analysis_results, metadata)

        patterns = {
            "color_trends": self.analyze_color_trends(combined_data),
            "composition_patterns": self.analyze_composition_patterns(combined_data),
            "temporal_trends": self.analyze_temporal_trends(combined_data),
            "tone_distribution": self.analyze_tone_distribution(combined_data),
            "engagement_correlation": self.analyze_engagement_correlation(combined_data),
            "seasonal_patterns": self.detect_seasonal_patterns(combined_data),
        }

        self.patterns = patterns
        return patterns

    def _combine_data(self, analysis_results: List[Dict], metadata: List[Dict]) -> List[Dict]:
        """Combine analysis results with metadata."""
        combined = []

        # Create lookup dictionary for analysis results
        analysis_lookup = {a.get("image_path"): a for a in analysis_results if "image_path" in a}

        for meta in metadata:
            filename = meta.get("filename")
            if filename in analysis_lookup:
                combined.append({**meta, **analysis_lookup[filename]})

        return combined

    def analyze_color_trends(self, data: List[Dict]) -> Dict:
        """
        Analyze color palette trends over time.

        Args:
            data: Combined analysis and metadata

        Returns:
            Dictionary with color trend analysis
        """
        # Extract all colors
        all_colors = []
        color_by_time = defaultdict(list)

        for item in data:
            if "color_analysis" not in item:
                continue

            palette = item["color_analysis"].get("palette", [])
            timestamp = item.get("timestamp", "")

            for color_info in palette:
                color_name = color_info.get("color_name")
                if color_name:
                    all_colors.append(color_name)
                    color_by_time[timestamp].append(color_name)

        # Count color frequencies
        color_counts = Counter(all_colors)

        # Calculate color consistency
        unique_colors = set(all_colors)
        color_diversity = len(unique_colors)

        # Find dominant color story
        dominant_colors = color_counts.most_common(5)

        # Analyze color transitions over time
        color_timeline = []
        for timestamp in sorted(color_by_time.keys()):
            colors = color_by_time[timestamp]
            if colors:
                most_common = Counter(colors).most_common(1)[0][0]
                color_timeline.append({
                    "timestamp": timestamp,
                    "dominant_color": most_common
                })

        return {
            "dominant_color_palette": [{"color": c, "count": cnt} for c, cnt in dominant_colors],
            "color_diversity": color_diversity,
            "total_color_instances": len(all_colors),
            "color_timeline": color_timeline,
            "color_consistency_score": self._calculate_consistency(color_counts)
        }

    def _calculate_consistency(self, counts: Counter) -> float:
        """Calculate consistency score based on distribution."""
        if not counts:
            return 0.0

        total = sum(counts.values())
        # Calculate Herfindahl index (concentration measure)
        h_index = sum((count/total)**2 for count in counts.values())
        return round(h_index, 3)

    def analyze_composition_patterns(self, data: List[Dict]) -> Dict:
        """
        Analyze composition and layout patterns.

        Args:
            data: Combined analysis and metadata

        Returns:
            Dictionary with composition pattern analysis
        """
        orientations = []
        balances = []
        complexities = []
        focal_regions = []

        for item in data:
            if "composition" not in item:
                continue

            comp = item["composition"]
            orientations.append(comp.get("orientation", "unknown"))
            complexities.append(comp.get("complexity", "unknown"))

            thirds = comp.get("rule_of_thirds", {})
            balances.append(thirds.get("balance", "unknown"))
            focal_regions.append(thirds.get("focal_region", "unknown"))

        return {
            "orientation_distribution": dict(Counter(orientations)),
            "balance_distribution": dict(Counter(balances)),
            "complexity_distribution": dict(Counter(complexities)),
            "focal_region_distribution": dict(Counter(focal_regions)),
            "preferred_orientation": Counter(orientations).most_common(1)[0][0] if orientations else None,
            "average_balance": self._get_mode(balances)
        }

    def _get_mode(self, items: List) -> str:
        """Get the most common item from a list."""
        if not items:
            return "unknown"
        counter = Counter(items)
        return counter.most_common(1)[0][0]

    def analyze_temporal_trends(self, data: List[Dict]) -> Dict:
        """
        Analyze how visual strategy changes over time.

        Args:
            data: Combined analysis and metadata

        Returns:
            Dictionary with temporal trend analysis
        """
        # Sort by timestamp
        sorted_data = sorted(
            [d for d in data if "timestamp" in d],
            key=lambda x: x["timestamp"]
        )

        if not sorted_data:
            return {"error": "No temporal data available"}

        # Analyze brightness over time
        brightness_timeline = []
        contrast_timeline = []
        saturation_timeline = []

        for item in sorted_data:
            timestamp = item.get("timestamp")
            brightness = item.get("brightness")
            contrast = item.get("contrast")

            if "dominant_tones" in item:
                saturation = item["dominant_tones"].get("saturation")
            else:
                saturation = None

            if timestamp and brightness is not None:
                brightness_timeline.append({
                    "timestamp": timestamp,
                    "brightness": brightness,
                    "contrast": contrast,
                    "saturation": saturation
                })

        # Calculate trends
        if brightness_timeline:
            brightness_values = [x["brightness"] for x in brightness_timeline]
            brightness_trend = self._calculate_trend(brightness_values)
        else:
            brightness_trend = "stable"

        return {
            "timeline": brightness_timeline,
            "brightness_trend": brightness_trend,
            "total_posts": len(sorted_data),
            "date_range": {
                "start": sorted_data[0].get("timestamp") if sorted_data else None,
                "end": sorted_data[-1].get("timestamp") if sorted_data else None
            }
        }

    def _calculate_trend(self, values: List[float]) -> str:
        """Calculate if values are increasing, decreasing, or stable."""
        if len(values) < 2:
            return "stable"

        # Simple linear regression
        x = np.arange(len(values))
        y = np.array(values)

        # Calculate slope
        slope = np.polyfit(x, y, 1)[0]

        if slope > 2:
            return "increasing"
        elif slope < -2:
            return "decreasing"
        else:
            return "stable"

    def analyze_tone_distribution(self, data: List[Dict]) -> Dict:
        """
        Analyze distribution of visual tones.

        Args:
            data: Combined analysis and metadata

        Returns:
            Dictionary with tone distribution analysis
        """
        tones = []
        temperatures = []

        for item in data:
            if "dominant_tones" not in item:
                continue

            tone_data = item["dominant_tones"]
            tones.append(tone_data.get("tone", "unknown"))
            temperatures.append(tone_data.get("temperature", "unknown"))

        return {
            "tone_distribution": dict(Counter(tones)),
            "temperature_distribution": dict(Counter(temperatures)),
            "dominant_tone": Counter(tones).most_common(1)[0][0] if tones else None,
            "dominant_temperature": Counter(temperatures).most_common(1)[0][0] if temperatures else None,
        }

    def analyze_engagement_correlation(self, data: List[Dict]) -> Dict:
        """
        Analyze correlation between visual features and engagement.

        Args:
            data: Combined analysis and metadata

        Returns:
            Dictionary with engagement correlation analysis
        """
        # Filter data with engagement metrics
        engagement_data = [
            d for d in data
            if "likes" in d and d.get("likes") is not None
        ]

        if not engagement_data:
            return {"error": "No engagement data available"}

        # Analyze by color
        color_engagement = defaultdict(list)
        tone_engagement = defaultdict(list)
        orientation_engagement = defaultdict(list)

        for item in engagement_data:
            likes = item["likes"]

            # Color analysis
            if "color_analysis" in item:
                palette = item["color_analysis"].get("palette", [])
                if palette:
                    primary_color = palette[0].get("color_name")
                    if primary_color:
                        color_engagement[primary_color].append(likes)

            # Tone analysis
            if "dominant_tones" in item:
                tone = item["dominant_tones"].get("tone")
                if tone:
                    tone_engagement[tone].append(likes)

            # Orientation analysis
            if "composition" in item:
                orientation = item["composition"].get("orientation")
                if orientation:
                    orientation_engagement[orientation].append(likes)

        # Calculate averages
        color_avg_engagement = {
            color: np.mean(likes) for color, likes in color_engagement.items()
        }

        tone_avg_engagement = {
            tone: np.mean(likes) for tone, likes in tone_engagement.items()
        }

        orientation_avg_engagement = {
            orient: np.mean(likes) for orient, likes in orientation_engagement.items()
        }

        # Find best performing
        best_color = max(color_avg_engagement.items(), key=lambda x: x[1]) if color_avg_engagement else None
        best_tone = max(tone_avg_engagement.items(), key=lambda x: x[1]) if tone_avg_engagement else None
        best_orientation = max(orientation_avg_engagement.items(), key=lambda x: x[1]) if orientation_avg_engagement else None

        return {
            "color_engagement": color_avg_engagement,
            "tone_engagement": tone_avg_engagement,
            "orientation_engagement": orientation_avg_engagement,
            "best_performing_color": best_color,
            "best_performing_tone": best_tone,
            "best_performing_orientation": best_orientation,
            "total_analyzed": len(engagement_data)
        }

    def detect_seasonal_patterns(self, data: List[Dict]) -> Dict:
        """
        Detect seasonal patterns in visual strategy.

        Args:
            data: Combined analysis and metadata

        Returns:
            Dictionary with seasonal pattern analysis
        """
        seasonal_data = defaultdict(lambda: {
            "colors": [],
            "tones": [],
            "brightness": [],
            "count": 0
        })

        for item in data:
            if "timestamp" not in item:
                continue

            try:
                # Parse timestamp
                dt = datetime.fromisoformat(item["timestamp"].replace('Z', '+00:00'))
                month = dt.month

                # Determine season (Northern Hemisphere)
                if month in [12, 1, 2]:
                    season = "winter"
                elif month in [3, 4, 5]:
                    season = "spring"
                elif month in [6, 7, 8]:
                    season = "summer"
                else:
                    season = "fall"

                # Collect seasonal data
                if "color_analysis" in item:
                    palette = item["color_analysis"].get("palette", [])
                    if palette:
                        seasonal_data[season]["colors"].append(palette[0].get("color_name"))

                if "dominant_tones" in item:
                    tone = item["dominant_tones"].get("tone")
                    if tone:
                        seasonal_data[season]["tones"].append(tone)

                if "brightness" in item:
                    seasonal_data[season]["brightness"].append(item["brightness"])

                seasonal_data[season]["count"] += 1

            except Exception as e:
                continue

        # Summarize seasonal patterns
        seasonal_summary = {}
        for season, data in seasonal_data.items():
            seasonal_summary[season] = {
                "post_count": data["count"],
                "dominant_colors": dict(Counter(data["colors"]).most_common(3)),
                "dominant_tones": dict(Counter(data["tones"]).most_common(3)),
                "avg_brightness": round(np.mean(data["brightness"]), 2) if data["brightness"] else None
            }

        return seasonal_summary

    def get_patterns(self) -> Dict:
        """Get all detected patterns."""
        return self.patterns
