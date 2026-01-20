# Beauty Ingredient Checker

A comprehensive web application designed to help people with acne-prone skin identify safe skincare products and avoid comedogenic (pore-clogging) ingredients.

## Overview

This app provides five powerful features:
1. **Ingredient Checker** - Analyze product ingredient lists for comedogenic ingredients
2. **🤖 AI Product Search** - NEW! Use AI to search for ANY product online and get instant ingredient analysis
3. **Database Search** - Search products in our curated database with safety scores
4. **Safe Ingredients List** - Browse 100+ safe ingredients with low comedogenic ratings
5. **Product Finder** - Discover recommended beauty products that won't cause breakouts

## What are Comedogenic Ingredients?

Comedogenic ingredients are substances that can clog pores and potentially cause acne breakouts. The comedogenic scale rates ingredients from 0-5:

- **0** - Won't clog pores (Safe)
- **1** - Low chance of clogging pores (Safe)
- **2** - Moderately low chance (Generally Safe)
- **3** - Moderate chance (Use with Caution)
- **4** - Fairly high chance (Avoid if Acne-Prone)
- **5** - High chance of clogging pores (Avoid)

## Features

### 1. Ingredient Checker
- Paste your product's ingredient list
- Get instant analysis of each ingredient
- See comedogenic ratings and benefits
- Visual summary of safe vs. risky ingredients

**How to use:**
1. Copy the ingredient list from your product
2. Paste it into the text area
3. Click "Check Ingredients"
4. Review the detailed analysis

### 2. 🤖 AI Product Search (NEW!)
- Search for **ANY** beauty product online, not just ones in our database
- AI automatically finds and extracts the complete ingredient list
- Get instant safety score (0-100) and detailed analysis
- Works with popular and obscure products alike

**Supported AI Providers:**
- OpenAI (GPT-4) - Most accurate
- Anthropic (Claude) - Most intelligent
- Groq (Llama 3.1) - Fast & FREE!

**How to use:**
1. Click "⚙️ API Configuration" and get a free API key from [Groq](https://console.groq.com/)
2. Paste your API key and click "Save"
3. Type any product name (e.g., "Cetaphil Daily Moisturizer")
4. Click "🔍 Search with AI"
5. Get complete analysis in seconds!

📖 **[Read the Full AI Setup Guide →](AI-SETUP-GUIDE.md)**

### 3. Database Search
- Search products from our curated database of 25+ popular items
- Click any product name for instant analysis
- See detailed safety scores and ingredient breakdowns
- Filter by brand or product name

### 4. Safe Ingredients List
- Browse 100+ skincare ingredients
- Filter by comedogenic rating (0, 1, or 2)
- Search by ingredient name
- Learn about benefits of each ingredient

**Example Safe Ingredients:**
- Hyaluronic Acid (Rating 0) - Powerful hydrator
- Niacinamide (Rating 0) - Reduces inflammation, minimizes pores
- Salicylic Acid (Rating 0) - Exfoliates inside pores
- Glycerin (Rating 0) - Excellent humectant
- Squalane (Rating 0) - Lightweight moisturizer

### 5. Product Finder
- Discover safe beauty products for acne-prone skin
- Filter by category (moisturizers, cleansers, serums, sunscreens, makeup)
- Exclude specific ingredients you want to avoid
- See detailed product information including:
  - Comedogenic rating
  - Key ingredients
  - Best skin types
  - Price range

**Featured Safe Brands:**
- CeraVe
- La Roche-Posay
- Neutrogena
- The Ordinary
- EltaMD
- Vanicream

## Technology Stack

- **HTML5** - Semantic structure
- **CSS3** - Modern, responsive design with gradients and animations
- **Vanilla JavaScript** - No dependencies, pure JS
- **Netlify Functions** - Serverless backend for AI API calls (eliminates CORS errors)
- **AI Integration** - OpenAI, Anthropic, and Groq support
- **Data-Driven** - Comprehensive ingredient and product databases

## File Structure

```
beauty-ingredient-checker/
├── index.html              # Main HTML structure
├── styles.css              # Comprehensive styling
├── app.js                  # Application logic
├── ai-search.js            # AI product search functionality
├── ingredients-data.js     # Ingredient database (100+ ingredients)
├── products-data.js        # Product database (25+ products)
├── netlify.toml            # Netlify deployment configuration
├── package.json            # Dependencies for serverless functions
├── netlify/
│   └── functions/
│       └── search-product.js  # Serverless backend for AI API calls
├── README.md              # Documentation
├── AI-SETUP-GUIDE.md      # AI provider setup guide
└── DEPLOYMENT-GUIDE.md    # Deployment instructions
```

## How to Use

1. **Open the App**
   - Simply open `index.html` in a web browser
   - No installation or build process required

2. **Navigate Tabs**
   - Click on the tabs to switch between features
   - Ingredient Checker | Safe Ingredients | Product Finder

3. **Check Product Ingredients**
   - Go to "Ingredient Checker" tab
   - Paste ingredient list (comma or line-separated)
   - Click "Check Ingredients"
   - Review the analysis

4. **Browse Safe Ingredients**
   - Go to "Safe Ingredients" tab
   - Use the search box to find specific ingredients
   - Filter by rating using checkboxes
   - Click on cards to see ingredient details

5. **Find Safe Products**
   - Go to "Product Finder" tab
   - Filter by category dropdown
   - Click on ingredient buttons to exclude them
   - Browse recommended products

## 🚀 Deployment

Want to deploy this app online with full AI functionality? **No more CORS errors!**

The app now includes a **serverless backend** using Netlify Functions that eliminates CORS issues when calling AI APIs.

### Quick Deploy to Netlify

1. Push your code to GitHub
2. Sign up for free at [netlify.com](https://www.netlify.com/)
3. Deploy from your GitHub repository
4. Your app will be live with working AI search!

📖 **[Read the Complete Deployment Guide →](DEPLOYMENT-GUIDE.md)**

The deployment guide includes:
- Step-by-step Netlify deployment instructions
- How to get free API keys for AI providers
- Testing guide for Demo Mode and real AI
- Troubleshooting tips
- Custom domain setup

### Local Development

For local testing with Netlify Functions:
```bash
# Install Netlify CLI
npm install -g netlify-cli

# Run locally with functions
cd beauty-ingredient-checker
netlify dev
```

The app will run at `http://localhost:8888` with full backend support.

## Ingredients to Avoid for Acne-Prone Skin

### High Comedogenic (Rating 4-5)
- Coconut Oil
- Cocoa Butter
- Isopropyl Myristate
- Isopropyl Palmitate
- Palm Oil
- Wheat Germ Oil
- Acetylated Lanolin

### Moderate Comedogenic (Rating 3)
- Corn Oil
- Evening Primrose Oil
- Mineral Oil (controversial)

## Safe Alternative Ingredients

### For Moisture
- Hyaluronic Acid
- Glycerin
- Squalane
- Ceramides

### For Oil Control
- Niacinamide
- Salicylic Acid
- Zinc Oxide

### For Anti-Aging
- Retinol
- Peptides
- Vitamin C

## Educational Purpose

This tool is part of the **ML-For-Beginners** curriculum, demonstrating:
- Data-driven web applications
- User interface design for health/beauty
- Practical application of classification systems
- Searchable databases and filtering

## Future Enhancements

Potential features to add:
- [ ] Machine Learning ingredient analysis
- [ ] User reviews and ratings
- [ ] Product price comparison
- [ ] Ingredient sensitivity tracking
- [ ] Personalized product recommendations
- [ ] Integration with product databases APIs
- [ ] Mobile app version
- [ ] Save favorite products
- [ ] Share results feature

## Data Sources

The comedogenic ratings are based on research and dermatological studies. However, individual skin reactions may vary. Always:
- Patch test new products
- Consult with a dermatologist
- Consider your specific skin type
- Monitor your skin's response

## Disclaimer

⚠️ **Important Notice**

This tool is for **educational purposes only**. It is not a substitute for professional medical advice.

- Everyone's skin is different
- Comedogenic ratings are general guidelines
- Some people may react to "safe" ingredients
- Always patch test new products
- Consult a dermatologist for personalized advice

## Contributing

To add more ingredients or products to the database:

1. Edit `ingredients-data.js` to add ingredients:
```javascript
{
    name: "Ingredient Name",
    rating: 0-5,
    benefits: "Description of benefits",
    category: "category type"
}
```

2. Edit `products-data.js` to add products:
```javascript
{
    name: "Product Name",
    brand: "Brand Name",
    category: "moisturizer|cleanser|serum|sunscreen|makeup",
    rating: 0-5,
    description: "Product description",
    keyIngredients: ["Ingredient 1", "Ingredient 2"],
    price: "$XX-XX",
    bestFor: "Skin type recommendations"
}
```

## Browser Compatibility

- ✅ Chrome (recommended)
- ✅ Firefox
- ✅ Safari
- ✅ Edge
- ✅ Mobile browsers

## License

This project is part of the Microsoft ML-For-Beginners curriculum and follows the repository's license.

## Acknowledgments

- Microsoft ML-For-Beginners Team
- Dermatological research on comedogenic ingredients
- Beauty and skincare community for ingredient awareness

## Contact & Support

For issues or suggestions:
- Open an issue in the ML-For-Beginners repository
- Contribute improvements via pull request

---

**Built with ❤️ for clearer, healthier skin**

Part of [ML-For-Beginners](https://github.com/microsoft/ML-For-Beginners) - Real-World Applications
