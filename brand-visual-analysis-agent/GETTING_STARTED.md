# Getting Started with Brand Visual Analysis Agent

## Quick Start (3 Steps)

### Step 1: Install Dependencies

```bash
cd /home/user/ML-For-Beginners/brand-visual-analysis-agent

# Install all dependencies
pip install -r requirements.txt
```

Or install just the core packages:
```bash
pip install numpy pillow scikit-learn matplotlib seaborn pandas requests
```

### Step 2: Prepare Your Images

Choose one of these options:

**Option A: Use Local Images** (Easiest)
1. Create a folder with brand images (JPG, PNG, etc.)
2. Note the folder path

**Option B: Analyze Instagram**
1. Know the Instagram username (e.g., "gucci")
2. Install: `pip install instaloader`

**Option C: Use Image URLs**
1. Collect a list of image URLs
2. Save them in a Python list

### Step 3: Run the Agent

**Interactive Quick Start:**
```bash
python quickstart.py
```
Follow the prompts to choose your analysis type.

**Or use Python directly:**

```python
# In Python or Jupyter notebook
import sys
sys.path.insert(0, 'src')

from brand_visual_agent import BrandVisualAnalysisAgent

# Create agent
agent = BrandVisualAnalysisAgent(brand_name="Gucci")

# Analyze local directory
agent.run_complete_analysis(
    platform="directory",
    directory="/path/to/brand/images"
)

# View results
agent.print_insights()
```

## Example Workflows

### Workflow 1: Analyze Your Brand's Instagram

```bash
cd /home/user/ML-For-Beginners/brand-visual-analysis-agent
python examples/example_instagram_analysis.py
```

Edit the file to change:
- `brand_name = "YourBrand"`
- `instagram_username = "yourbrand"`

### Workflow 2: Compare Multiple Brands

```bash
python examples/example_brand_comparison.py
```

### Workflow 3: Regional Analysis

```bash
python examples/example_regional_analysis.py
```

### Workflow 4: Local Images

```bash
python examples/example_local_analysis.py
```

## What You'll Get

After running the analysis, check the `output/` directory:

```
output/
  yourbrand/
    ├── yourbrand_analysis_report.html  ← Open this in browser!
    ├── yourbrand_analysis_data.json     ← Raw data
    ├── metadata.json                    ← Image metadata
    ├── visualizations/
    │   ├── color_palette.png
    │   ├── composition_patterns.png
    │   ├── tone_distribution.png
    │   ├── temporal_trends.png
    │   ├── engagement_correlation.png
    │   └── seasonal_patterns.png
    └── [platform]/
        └── *.jpg                        ← Collected images
```

## Understanding the Output

### HTML Report
- **Executive Summary**: Overview of images analyzed
- **Color Strategy**: Dominant colors and evolution
- **Composition Patterns**: Visual layouts and balance
- **Tone Analysis**: Warm/cool, vibrant/muted classification
- **Temporal Trends**: Changes over time
- **Engagement Insights**: What drives performance
- **Seasonal Patterns**: How strategy varies by season

### Visualizations
- **Color Palette**: Bar chart of dominant colors
- **Composition**: Heatmaps showing visual focus
- **Temporal**: Line graphs showing trends
- **Engagement**: Correlation between visuals and likes

## Common Use Cases

### 1. Understand Your Brand's Visual Identity

```python
agent = BrandVisualAnalysisAgent(brand_name="MyBrand")
agent.run_complete_analysis(platform="directory", directory="my_images/")

summary = agent.get_summary()
print(f"Top colors: {summary['top_colors']}")
print(f"Dominant tone: {summary['dominant_tone']}")
```

### 2. Track Seasonal Changes

```python
# Analyze last 100 posts to see seasonal patterns
agent.run_complete_analysis(
    platform="instagram",
    username="mybrand",
    limit=100  # More posts = better seasonal detection
)

# Check seasonal patterns
seasonal = agent.patterns['seasonal_patterns']
for season, data in seasonal.items():
    print(f"{season}: {data['dominant_colors']}")
```

### 3. Benchmark Against Competitors

```python
brands = ["MyBrand", "Competitor1", "Competitor2"]

for brand in brands:
    agent = BrandVisualAnalysisAgent(brand_name=brand)
    agent.run_complete_analysis(...)
    summary = agent.get_summary()
    # Compare summaries
```

### 4. Optimize for Engagement

```python
agent.run_complete_analysis(platform="instagram", ...)

# Check what performs best
engagement = agent.patterns['engagement_correlation']
print(f"Best color: {engagement['best_performing_color']}")
print(f"Best tone: {engagement['best_performing_tone']}")
```

## Troubleshooting

### "Module not found" Error
```bash
# Make sure you're in the right directory
cd /home/user/ML-For-Beginners/brand-visual-analysis-agent

# Install dependencies
pip install -r requirements.txt
```

### Instagram Rate Limiting
- Start with fewer posts: `limit=20`
- Add delays between requests
- Use authenticated sessions (see USAGE_GUIDE.md)

### "No images found"
- Check directory path is correct
- Ensure images are .jpg, .png, .jpeg, or .gif
- Verify folder contains actual image files

### Low Quality Analysis
- Use more images (50-100 recommended)
- Include images from different time periods
- Ensure images are brand-relevant

## Next Steps

1. **Read the docs**:
   - `README.md` - Project overview
   - `USAGE_GUIDE.md` - Detailed usage examples
   - `ARCHITECTURE.md` - Technical details

2. **Explore examples**:
   - Check `examples/` directory
   - Modify examples for your needs

3. **Customize**:
   - Adjust color palette size
   - Add custom analysis metrics
   - Create your own visualizations

4. **Scale up**:
   - Analyze multiple brands
   - Track changes over time
   - Build dashboards with the data

## Getting Help

### Documentation
- Full API reference in `USAGE_GUIDE.md`
- Architecture details in `ARCHITECTURE.md`

### Example Commands

```bash
# Quick test with sample data
python quickstart.py

# Analyze Instagram (20 posts)
python -c "
from src.brand_visual_agent import BrandVisualAnalysisAgent
agent = BrandVisualAnalysisAgent('TestBrand')
agent.run_complete_analysis(platform='instagram', username='nike', limit=20)
"

# Check what files were created
ls -R output/

# View the report
# Open output/testbrand/testbrand_analysis_report.html in browser
```

## Tips for Best Results

1. **Use 30-50 images minimum** for meaningful patterns
2. **Include diverse time periods** for temporal analysis
3. **Higher resolution images** = better color analysis
4. **Brand-only content** (no user-generated content) for accuracy
5. **Regular updates** to track strategy evolution

---

**Ready to start?** Run `python quickstart.py` and choose your analysis type!
