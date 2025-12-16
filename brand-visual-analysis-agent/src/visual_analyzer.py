"""
Visual Analyzer Module
Analyzes visual elements of brand images including colors, composition, and themes.
"""

import os
from typing import List, Dict, Tuple, Optional
from pathlib import Path
import numpy as np
from PIL import Image
import colorsys
from collections import Counter


class VisualAnalyzer:
    """Analyzes visual elements of brand images."""

    def __init__(self):
        """Initialize the VisualAnalyzer."""
        self.analysis_results = []

    def analyze_image(self, image_path: str) -> Dict:
        """
        Perform comprehensive visual analysis on a single image.

        Args:
            image_path: Path to the image file

        Returns:
            Dictionary containing analysis results
        """
        try:
            img = Image.open(image_path)

            analysis = {
                "image_path": image_path,
                "dimensions": img.size,
                "aspect_ratio": img.size[0] / img.size[1],
                "file_size": os.path.getsize(image_path),
                "color_analysis": self.extract_color_palette(img),
                "brightness": self.calculate_brightness(img),
                "contrast": self.calculate_contrast(img),
                "composition": self.analyze_composition(img),
                "dominant_tones": self.analyze_color_tones(img),
            }

            self.analysis_results.append(analysis)
            return analysis

        except Exception as e:
            print(f"Error analyzing {image_path}: {e}")
            return {}

    def extract_color_palette(self, img: Image.Image, num_colors: int = 10) -> Dict:
        """
        Extract the dominant color palette from an image.

        Args:
            img: PIL Image object
            num_colors: Number of dominant colors to extract

        Returns:
            Dictionary with color palette information
        """
        # Resize for performance
        img_small = img.copy()
        img_small.thumbnail((150, 150))

        # Convert to RGB if needed
        if img_small.mode != 'RGB':
            img_small = img_small.convert('RGB')

        # Get pixel data
        pixels = np.array(img_small).reshape(-1, 3)

        # Use k-means-like clustering to find dominant colors
        from sklearn.cluster import KMeans

        kmeans = KMeans(n_clusters=min(num_colors, len(pixels)), random_state=42, n_init=10)
        kmeans.fit(pixels)

        # Get colors and their percentages
        colors = kmeans.cluster_centers_.astype(int)
        labels = kmeans.labels_
        counts = Counter(labels)
        total_pixels = len(labels)

        palette = []
        for idx, color in enumerate(colors):
            percentage = (counts[idx] / total_pixels) * 100
            hex_color = '#{:02x}{:02x}{:02x}'.format(color[0], color[1], color[2])

            palette.append({
                "rgb": color.tolist(),
                "hex": hex_color,
                "percentage": round(percentage, 2),
                "color_name": self.get_color_name(color)
            })

        # Sort by percentage
        palette = sorted(palette, key=lambda x: x['percentage'], reverse=True)

        return {
            "palette": palette,
            "primary_color": palette[0] if palette else None,
            "color_diversity": len(set(labels)),
        }

    def get_color_name(self, rgb: np.ndarray) -> str:
        """
        Get a human-readable name for an RGB color.

        Args:
            rgb: RGB color as numpy array

        Returns:
            Color name string
        """
        r, g, b = int(rgb[0]), int(rgb[1]), int(rgb[2])

        # Convert to HSV for better color categorization
        h, s, v = colorsys.rgb_to_hsv(r/255, g/255, b/255)
        h = h * 360  # Convert to degrees

        # Define color ranges
        if v < 0.2:
            return "black"
        elif v > 0.8 and s < 0.2:
            return "white"
        elif s < 0.2:
            return "gray"
        elif 0 <= h < 15 or 345 <= h <= 360:
            return "red"
        elif 15 <= h < 45:
            return "orange"
        elif 45 <= h < 70:
            return "yellow"
        elif 70 <= h < 155:
            return "green"
        elif 155 <= h < 185:
            return "cyan"
        elif 185 <= h < 260:
            return "blue"
        elif 260 <= h < 290:
            return "purple"
        elif 290 <= h < 345:
            return "pink"
        else:
            return "unknown"

    def calculate_brightness(self, img: Image.Image) -> float:
        """
        Calculate average brightness of an image.

        Args:
            img: PIL Image object

        Returns:
            Brightness value (0-255)
        """
        if img.mode != 'L':
            img_gray = img.convert('L')
        else:
            img_gray = img

        pixels = np.array(img_gray)
        return float(np.mean(pixels))

    def calculate_contrast(self, img: Image.Image) -> float:
        """
        Calculate image contrast using standard deviation.

        Args:
            img: PIL Image object

        Returns:
            Contrast value
        """
        if img.mode != 'L':
            img_gray = img.convert('L')
        else:
            img_gray = img

        pixels = np.array(img_gray)
        return float(np.std(pixels))

    def analyze_composition(self, img: Image.Image) -> Dict:
        """
        Analyze image composition and layout.

        Args:
            img: PIL Image object

        Returns:
            Dictionary with composition metrics
        """
        width, height = img.size

        # Determine orientation
        if width > height:
            orientation = "landscape"
        elif height > width:
            orientation = "portrait"
        else:
            orientation = "square"

        # Analyze layout using rule of thirds
        thirds_analysis = self.analyze_rule_of_thirds(img)

        return {
            "orientation": orientation,
            "aspect_ratio": round(width / height, 2),
            "rule_of_thirds": thirds_analysis,
            "complexity": self.estimate_visual_complexity(img)
        }

    def analyze_rule_of_thirds(self, img: Image.Image) -> Dict:
        """
        Analyze image based on rule of thirds composition.

        Args:
            img: PIL Image object

        Returns:
            Dictionary with rule of thirds analysis
        """
        width, height = img.size
        pixels = np.array(img)

        # Define third boundaries
        h_third = height // 3
        w_third = width // 3

        # Extract regions
        regions = {
            "top_left": pixels[:h_third, :w_third],
            "top_center": pixels[:h_third, w_third:2*w_third],
            "top_right": pixels[:h_third, 2*w_third:],
            "center_left": pixels[h_third:2*h_third, :w_third],
            "center": pixels[h_third:2*h_third, w_third:2*w_third],
            "center_right": pixels[h_third:2*h_third, 2*w_third:],
            "bottom_left": pixels[2*h_third:, :w_third],
            "bottom_center": pixels[2*h_third:, w_third:2*w_third],
            "bottom_right": pixels[2*h_third:, 2*w_third:],
        }

        # Calculate average brightness for each region
        region_brightness = {}
        for name, region in regions.items():
            if len(region.shape) == 3:
                gray = np.mean(region, axis=2)
            else:
                gray = region
            region_brightness[name] = float(np.mean(gray))

        # Find focal points (regions with highest variance)
        region_variance = {}
        for name, region in regions.items():
            if len(region.shape) == 3:
                gray = np.mean(region, axis=2)
            else:
                gray = region
            region_variance[name] = float(np.var(gray))

        focal_region = max(region_variance, key=region_variance.get)

        return {
            "region_brightness": region_brightness,
            "focal_region": focal_region,
            "balance": self.calculate_balance(region_brightness)
        }

    def calculate_balance(self, region_brightness: Dict) -> str:
        """Calculate visual balance of the image."""
        left_brightness = (
            region_brightness["top_left"] +
            region_brightness["center_left"] +
            region_brightness["bottom_left"]
        ) / 3

        right_brightness = (
            region_brightness["top_right"] +
            region_brightness["center_right"] +
            region_brightness["bottom_right"]
        ) / 3

        diff = abs(left_brightness - right_brightness)

        if diff < 10:
            return "balanced"
        elif left_brightness > right_brightness:
            return "left_heavy"
        else:
            return "right_heavy"

    def estimate_visual_complexity(self, img: Image.Image) -> str:
        """
        Estimate visual complexity of the image.

        Args:
            img: PIL Image object

        Returns:
            Complexity level: "low", "medium", or "high"
        """
        # Use edge detection as a proxy for complexity
        img_gray = img.convert('L')
        pixels = np.array(img_gray)

        # Simple edge detection using gradient
        dy, dx = np.gradient(pixels.astype(float))
        edge_strength = np.sqrt(dx**2 + dy**2)
        avg_edge = np.mean(edge_strength)

        if avg_edge < 10:
            return "low"
        elif avg_edge < 20:
            return "medium"
        else:
            return "high"

    def analyze_color_tones(self, img: Image.Image) -> Dict:
        """
        Analyze overall color tones and temperature.

        Args:
            img: PIL Image object

        Returns:
            Dictionary with color tone analysis
        """
        img_small = img.copy()
        img_small.thumbnail((100, 100))

        if img_small.mode != 'RGB':
            img_small = img_small.convert('RGB')

        pixels = np.array(img_small).reshape(-1, 3)
        avg_color = np.mean(pixels, axis=0)

        # Calculate color temperature
        r, g, b = avg_color
        temperature = self.calculate_color_temperature(r, g, b)

        # Calculate saturation
        hsv_pixels = np.array([colorsys.rgb_to_hsv(p[0]/255, p[1]/255, p[2]/255) for p in pixels])
        avg_saturation = np.mean(hsv_pixels[:, 1])

        return {
            "average_rgb": avg_color.tolist(),
            "temperature": temperature,
            "saturation": float(avg_saturation),
            "tone": self.classify_tone(temperature, avg_saturation)
        }

    def calculate_color_temperature(self, r: float, g: float, b: float) -> str:
        """Calculate color temperature (warm/cool/neutral)."""
        if r > b + 20:
            return "warm"
        elif b > r + 20:
            return "cool"
        else:
            return "neutral"

    def classify_tone(self, temperature: str, saturation: float) -> str:
        """Classify overall image tone."""
        if saturation < 0.2:
            return "muted"
        elif saturation > 0.6:
            if temperature == "warm":
                return "vibrant_warm"
            elif temperature == "cool":
                return "vibrant_cool"
            else:
                return "vibrant"
        else:
            if temperature == "warm":
                return "moderate_warm"
            elif temperature == "cool":
                return "moderate_cool"
            else:
                return "moderate"

    def get_analysis_results(self) -> List[Dict]:
        """Get all analysis results."""
        return self.analysis_results
