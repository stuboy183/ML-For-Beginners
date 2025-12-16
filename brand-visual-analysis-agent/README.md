# Brand Visual Analysis Agent

An intelligent agent that captures and analyzes brand visual strategy across social media platforms.

## Features

- **Multi-Platform Image Collection**: Capture images from Instagram, Twitter/X, Facebook, and other platforms
- **Visual Analysis**: Extract color palettes, identify composition patterns, and analyze visual themes
- **Temporal Analysis**: Track visual strategy changes over time and seasons
- **Regional Analysis**: Compare visual strategies across different geographic regions
- **Pattern Recognition**: Identify recurring visual elements, color stories, and campaign themes
- **Comprehensive Reporting**: Generate detailed reports with visualizations

## Capabilities

1. **Color Story Analysis**: Extract dominant colors, color palettes, and seasonal color shifts
2. **Composition Analysis**: Identify shot types, framing, and visual layouts
3. **Temporal Trends**: Track how visual strategy evolves over time
4. **Regional Comparison**: Compare brand presentation across different markets
5. **Content Classification**: Categorize content by type (product, lifestyle, campaign, etc.)

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```python
from src.brand_visual_agent import BrandVisualAnalysisAgent

# Initialize the agent
agent = BrandVisualAnalysisAgent(brand_name="Gucci")

# Collect images from Instagram
agent.collect_images(
    platform="instagram",
    limit=100,
    region="global"
)

# Analyze visual strategy
analysis = agent.analyze_visual_strategy()

# Generate report
agent.generate_report(output_path="output/gucci_analysis.html")
```

## Architecture

- `brand_visual_agent.py`: Main orchestration agent
- `image_collector.py`: Social media image collection
- `visual_analyzer.py`: Image analysis and feature extraction
- `pattern_detector.py`: Pattern recognition and trend analysis
- `report_generator.py`: Visualization and reporting

## Output

The agent generates:
- Color palette analysis by time period
- Visual theme classification
- Seasonal trend reports
- Regional comparison charts
- Comprehensive HTML reports with visualizations
