# Brand Visual Analysis Agent - Usage Guide

## Table of Contents
1. [Quick Start](#quick-start)
2. [Installation](#installation)
3. [Basic Usage](#basic-usage)
4. [Advanced Features](#advanced-features)
5. [Use Cases](#use-cases)
6. [API Reference](#api-reference)
7. [Troubleshooting](#troubleshooting)

## Quick Start

```python
from src.brand_visual_agent import BrandVisualAnalysisAgent

# Initialize agent
agent = BrandVisualAnalysisAgent(brand_name="Gucci")

# Run complete analysis
agent.run_complete_analysis(
    platform="instagram",
    username="gucci",
    limit=50
)

# View insights
agent.print_insights()
```

## Installation

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Optional: Instagram Authentication

For large-scale Instagram scraping, you may need to configure authentication:

```python
# Create a .env file with your credentials
INSTAGRAM_USERNAME=your_username
INSTAGRAM_PASSWORD=your_password
```

## Basic Usage

### Scenario 1: Analyze Instagram Account

```python
from src.brand_visual_agent import BrandVisualAnalysisAgent

agent = BrandVisualAnalysisAgent(brand_name="YourBrand")
agent.run_complete_analysis(
    platform="instagram",
    username="yourbrand_instagram",
    limit=100
)
```

### Scenario 2: Analyze Local Images

```python
agent = BrandVisualAnalysisAgent(brand_name="YourBrand")
agent.run_complete_analysis(
    platform="directory",
    directory="/path/to/images"
)
```

### Scenario 3: Analyze from URL List

```python
urls = [
    "https://example.com/image1.jpg",
    "https://example.com/image2.jpg",
    # ... more URLs
]

agent = BrandVisualAnalysisAgent(brand_name="YourBrand")
agent.collect_images(platform="url_list", urls=urls)
agent.analyze_images()
agent.detect_patterns()
agent.generate_report()
```

## Advanced Features

### Step-by-Step Analysis

For more control over the analysis pipeline:

```python
agent = BrandVisualAnalysisAgent(brand_name="YourBrand")

# Step 1: Collect images
agent.collect_images(
    platform="instagram",
    username="yourbrand",
    limit=50
)

# Step 2: Analyze visual elements
agent.analyze_images()

# Step 3: Detect patterns
patterns = agent.detect_patterns()

# Step 4: Generate report
report_path = agent.generate_report()
```

### Custom Analysis

```python
# Analyze specific images only
image_paths = [
    "output/yourbrand/instagram/image1.jpg",
    "output/yourbrand/instagram/image2.jpg"
]
agent.analyze_images(image_paths=image_paths)
```

### Save and Load State

```python
# Save current analysis state
agent.save_state("analysis_state.json")

# Load previous analysis
agent.load_state("analysis_state.json")
agent.generate_report()  # Generate new report from loaded state
```

### Access Raw Data

```python
# Get patterns
patterns = agent.patterns

# Get specific pattern types
color_trends = patterns["color_trends"]
composition_patterns = patterns["composition_patterns"]
temporal_trends = patterns["temporal_trends"]

# Get analysis results
analysis_results = agent.analysis_results

# Get metadata
metadata = agent.metadata
```

## Use Cases

### 1. Competitor Analysis

Analyze and compare multiple competitor brands:

```python
brands = ["Gucci", "Louis Vuitton", "Prada"]
summaries = []

for brand in brands:
    agent = BrandVisualAnalysisAgent(brand_name=brand)
    agent.run_complete_analysis(
        platform="instagram",
        username=brand.lower().replace(" ", ""),
        limit=50
    )
    summaries.append(agent.get_summary())

# Compare summaries
for summary in summaries:
    print(f"{summary['brand']}: {summary['top_colors']}")
```

### 2. Campaign Performance Analysis

Track visual changes during a campaign:

```python
agent = BrandVisualAnalysisAgent(brand_name="YourBrand")
agent.run_complete_analysis(
    platform="instagram",
    username="yourbrand",
    limit=100
)

# Check temporal trends
temporal = agent.patterns["temporal_trends"]
print(f"Brightness trend: {temporal['brightness_trend']}")

# Check engagement correlation
engagement = agent.patterns["engagement_correlation"]
print(f"Best performing color: {engagement['best_performing_color']}")
```

### 3. Regional Strategy Comparison

Compare brand presentation across regions:

```python
regions = {
    "Global": "yourbrand",
    "Japan": "yourbrand_jp",
    "Europe": "yourbrand_eu"
}

regional_insights = {}

for region, username in regions.items():
    agent = BrandVisualAnalysisAgent(brand_name=f"YourBrand_{region}")
    agent.run_complete_analysis(
        platform="instagram",
        username=username,
        limit=30
    )
    regional_insights[region] = agent.get_summary()
```

### 4. Seasonal Pattern Analysis

Identify seasonal visual strategies:

```python
agent = BrandVisualAnalysisAgent(brand_name="YourBrand")
agent.run_complete_analysis(
    platform="instagram",
    username="yourbrand",
    limit=200  # Larger sample for seasonal analysis
)

seasonal = agent.patterns["seasonal_patterns"]
for season, data in seasonal.items():
    print(f"{season}: {data['dominant_colors']}")
```

## API Reference

### BrandVisualAnalysisAgent

#### `__init__(brand_name: str, output_dir: str = "output")`
Initialize the agent.

#### `collect_images(platform: str, **kwargs) -> int`
Collect images from specified platform.

**Parameters:**
- `platform`: "instagram", "url_list", or "directory"
- `**kwargs`: Platform-specific parameters

**Returns:** Number of images collected

#### `analyze_images(image_paths: Optional[List[str]] = None) -> int`
Analyze visual elements of images.

**Returns:** Number of images analyzed

#### `detect_patterns() -> Dict`
Detect patterns across analyzed images.

**Returns:** Dictionary of detected patterns

#### `generate_report(output_path: Optional[str] = None) -> str`
Generate comprehensive HTML report.

**Returns:** Path to generated report

#### `run_complete_analysis(platform: str, **kwargs) -> str`
Run the complete analysis pipeline.

**Returns:** Path to generated report

#### `get_summary() -> Dict`
Get analysis summary.

#### `print_insights()`
Print key insights to console.

#### `save_state(filepath: str)`
Save current agent state.

#### `load_state(filepath: str)`
Load previously saved state.

### Pattern Types

The `detect_patterns()` method returns a dictionary with:

- `color_trends`: Dominant colors, color timeline, consistency
- `composition_patterns`: Orientation, balance, complexity, focal regions
- `temporal_trends`: Changes over time, brightness/contrast trends
- `tone_distribution`: Visual tones and color temperature
- `engagement_correlation`: Visual features vs. engagement metrics
- `seasonal_patterns`: Seasonal variations in visual strategy

## Output Files

After running analysis, you'll find:

```
output/
  yourbrand/
    instagram/
      *.jpg                    # Collected images
    visualizations/
      color_palette.png        # Color palette visualization
      composition_patterns.png # Composition analysis
      tone_distribution.png    # Tone analysis
      temporal_trends.png      # Temporal trends
      engagement_correlation.png # Engagement analysis
      seasonal_patterns.png    # Seasonal patterns
    yourbrand_analysis_report.html  # Main HTML report
    yourbrand_analysis_data.json    # Raw JSON data
    metadata.json                    # Image metadata
```

## Troubleshooting

### Instagram Rate Limiting

If you hit rate limits:
- Reduce the `limit` parameter
- Add delays between requests
- Use authenticated sessions

### Missing Dependencies

```bash
# Install all dependencies
pip install -r requirements.txt

# Install specific packages
pip install instaloader  # For Instagram
pip install scikit-learn # For color clustering
```

### Memory Issues with Large Datasets

For large image collections:
```python
# Process in batches
agent.collect_images(platform="instagram", username="brand", limit=50)
agent.analyze_images()
agent.save_state("checkpoint1.json")

# Continue with more images
agent.collect_images(platform="instagram", username="brand", limit=50)
agent.analyze_images()
```

### No Engagement Data

If engagement correlation shows "No engagement data available":
- Ensure you're collecting from Instagram (which includes likes)
- The metadata must contain "likes" field

## Best Practices

1. **Start Small**: Begin with 20-30 images to test the pipeline
2. **Regular Checkpoints**: Save state regularly for large analyses
3. **Clean Data**: Ensure collected images are brand-relevant
4. **Compare Periods**: Analyze different time periods separately
5. **Document Findings**: Keep notes on insights for reports

## Examples

See the `examples/` directory for complete working examples:
- `example_instagram_analysis.py`: Basic Instagram analysis
- `example_local_analysis.py`: Analyze local images
- `example_brand_comparison.py`: Compare multiple brands
- `example_regional_analysis.py`: Regional comparison

## Support

For issues, questions, or contributions:
- Check the troubleshooting section
- Review example scripts
- Consult the main README.md
