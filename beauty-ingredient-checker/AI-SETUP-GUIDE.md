# AI Product Search Setup Guide

## 🤖 What is AI Product Search?

The AI Product Search feature allows you to search for **ANY** beauty product online (not just the ones in our database) and automatically get:
- Complete ingredient list
- Safety score (0-100)
- Detailed analysis of each ingredient
- Verdict on whether it's safe for acne-prone skin

## How It Works

1. You type any product name (e.g., "Cetaphil Daily Moisturizer")
2. AI searches its knowledge base for that product
3. AI extracts the complete ingredient list
4. Our app analyzes each ingredient for comedogenic rating
5. You get a full safety report!

## 🔑 Getting Started - API Key Setup

To use AI search, you need an API key from one of these providers:

### Option 1: OpenAI (GPT-4) - Recommended
**Best for: Accurate results, widely available**

1. Go to [https://platform.openai.com/api-keys](https://platform.openai.com/api-keys)
2. Sign up or log in
3. Click "Create new secret key"
4. Copy the key (starts with `sk-...`)
5. Paste it into the app

**Pricing:** Pay-as-you-go, ~$0.01-0.02 per product search

### Option 2: Groq (Mixtral) - Fastest & Free
**Best for: Free tier, fast responses**

1. Go to [https://console.groq.com/](https://console.groq.com/)
2. Sign up with GitHub or email
3. Go to API Keys section
4. Create a new API key
5. Copy and paste it into the app

**Pricing:** FREE tier with generous limits!

### Option 3: Anthropic (Claude) - Most Intelligent
**Best for: Complex products, detailed analysis**

1. Go to [https://console.anthropic.com/](https://console.anthropic.com/)
2. Sign up or log in
3. Get your API key from the dashboard
4. Copy and paste it into the app

**Pricing:** Pay-as-you-go, ~$0.01-0.03 per product search

## 📝 Step-by-Step Setup

### Step 1: Choose Your Provider

In the app, click on the **"🤖 AI Product Search"** tab, then click **"⚙️ API Configuration"**.

You'll see three options:
- ⭕ OpenAI (GPT-4)
- ⭕ Anthropic (Claude)
- ⭕ Groq (Fast & Free)

Select the one you want to use.

### Step 2: Get Your API Key

Click the **"Get API Key"** link next to your chosen provider. This will open their website.

Follow the provider's instructions to:
1. Create an account (if you don't have one)
2. Navigate to API Keys section
3. Create a new API key
4. **COPY the key** (you won't be able to see it again!)

### Step 3: Save Your API Key

1. Return to the Beauty Ingredient Checker app
2. Paste your API key into the input field
3. Click **"Save API Key"**
4. You should see: "API key saved successfully! ✓"

**Security Note:** Your API key is stored **only in your browser** (localStorage). It never leaves your computer or gets sent to our servers.

### Step 4: Start Searching!

Now you can search for any product:

1. Type a product name (e.g., "Drunk Elephant C-Firma Day Serum")
2. Click **"🔍 Search with AI"**
3. Wait 5-10 seconds while AI finds the ingredients
4. Get your complete analysis!

## 🎯 Example Products to Try

Once you have your API key set up, try these:

- **Cetaphil Daily Facial Moisturizer** - Popular drugstore moisturizer
- **Drunk Elephant C-Firma Day Serum** - Vitamin C serum
- **Glossier Priming Moisturizer Rich** - Cult favorite moisturizer
- **Kiehl's Ultra Facial Cream** - Classic moisturizer
- **The Inkey List Niacinamide** - Affordable serum
- **Versed Dew Point Moisturizing Gel-Cream** - Lightweight moisturizer

## ❓ Troubleshooting

### "Please configure your API key first!"
- Make sure you clicked "Save API Key" after pasting it
- Try refreshing the page and entering it again

### "Error: Invalid API key"
- Your API key might be incorrect
- Make sure you copied the entire key
- Check that you selected the right provider

### "Error: Rate limit exceeded"
- You've made too many requests
- Wait a few minutes and try again
- Consider upgrading your API plan

### "Could not find ingredients for this product"
- The product might be too new or obscure
- Try searching with the full product name and brand
- Try a different AI provider

### "API Error: [some error]"
- Check your internet connection
- Make sure you have credits in your API account
- Try a different provider

## 💰 Cost Comparison

### Groq (Recommended for Beginners)
- **FREE tier**: Very generous limits
- **Speed**: Fastest responses (2-5 seconds)
- **Accuracy**: Good for most products

### OpenAI
- **Cost**: ~$0.01-0.02 per search
- **Speed**: Medium (5-10 seconds)
- **Accuracy**: Excellent, most comprehensive

### Anthropic
- **Cost**: ~$0.01-0.03 per search
- **Speed**: Medium (5-10 seconds)
- **Accuracy**: Excellent, very detailed

## 🔒 Privacy & Security

### Your API Key
- Stored **locally** in your browser only
- Never sent to our servers
- Can be cleared anytime by clearing browser data

### Product Searches
- Sent directly to the AI provider you chose
- Not stored or logged by our app
- Subject to the AI provider's privacy policy

### How to Remove Your API Key
1. Clear your browser's localStorage, OR
2. Open browser console (F12)
3. Type: `localStorage.removeItem('beauty_checker_ai_config')`
4. Press Enter

## 🚀 Advanced Tips

### Getting Better Results
1. **Use full product names**: "Neutrogena Hydro Boost Water Gel" is better than just "Hydro Boost"
2. **Include brand name**: Helps AI find the exact product
3. **Be specific**: "CeraVe Moisturizing Cream" vs "CeraVe cream"

### Saving Money
1. **Start with Groq**: It's free!
2. **Use database search first**: Check if the product is already in our database
3. **Batch your searches**: Search multiple products at once to plan your routine

### Understanding Results
- **Score 90-100**: Excellent for acne-prone skin
- **Score 75-89**: Good choice, mostly safe
- **Score 50-74**: Fair, has some moderate ingredients
- **Score 0-49**: Not recommended, contains comedogenic ingredients

## 📞 Support

If you need help:
1. Check this guide first
2. Try the different example products
3. Test with a different AI provider
4. Open an issue on GitHub

## 🎓 Learning Resources

Want to learn more about the technology?

- [OpenAI API Documentation](https://platform.openai.com/docs)
- [Anthropic Claude API](https://docs.anthropic.com/)
- [Groq API Documentation](https://console.groq.com/docs)

---

**Happy Product Hunting! 🧴✨**

Remember: This tool is for educational purposes. Always patch test new products and consult with a dermatologist for personalized advice.
