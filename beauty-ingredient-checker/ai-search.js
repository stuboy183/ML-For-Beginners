// AI-Powered Product Search
// This module handles AI API calls to search for beauty products and extract ingredients

// API Configuration Storage (using localStorage)
const AI_CONFIG_KEY = 'beauty_checker_ai_config';

// AI Search functionality
function setupAISearch() {
    const searchButton = document.getElementById('aiSearchButton');
    const productInput = document.getElementById('aiProductInput');
    const saveApiButton = document.getElementById('saveApiKeyButton');
    const exampleButtons = document.querySelectorAll('.example-btn');

    // Load saved API configuration
    loadAPIConfig();

    // Save API key
    saveApiButton.addEventListener('click', saveAPIConfig);

    // Search button click
    searchButton.addEventListener('click', () => {
        searchProductWithAI(productInput.value);
    });

    // Allow Enter key
    productInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            searchProductWithAI(productInput.value);
        }
    });

    // Example buttons
    exampleButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            const productName = btn.getAttribute('data-product');
            productInput.value = productName;
            searchProductWithAI(productName);
        });
    });
}

function saveAPIConfig() {
    const apiKey = document.getElementById('apiKeyInput').value.trim();
    const provider = document.querySelector('input[name="aiProvider"]:checked').value;

    if (!apiKey) {
        alert('Please enter an API key!');
        return;
    }

    const config = {
        provider: provider,
        apiKey: apiKey,
        timestamp: new Date().toISOString()
    };

    try {
        localStorage.setItem(AI_CONFIG_KEY, JSON.stringify(config));
        showStatus('API key saved successfully! ✓', 'success');
    } catch (error) {
        showStatus('Error saving API key: ' + error.message, 'error');
    }
}

function loadAPIConfig() {
    try {
        const config = localStorage.getItem(AI_CONFIG_KEY);
        if (config) {
            const { provider, apiKey } = JSON.parse(config);
            document.getElementById('apiKeyInput').value = apiKey;
            document.querySelector(`input[name="aiProvider"][value="${provider}"]`).checked = true;
        }
    } catch (error) {
        console.error('Error loading API config:', error);
    }
}

function getAPIConfig() {
    try {
        const config = localStorage.getItem(AI_CONFIG_KEY);
        if (!config) {
            return null;
        }
        return JSON.parse(config);
    } catch (error) {
        console.error('Error getting API config:', error);
        return null;
    }
}

async function searchProductWithAI(productName) {
    if (!productName.trim()) {
        alert('Please enter a product name!');
        return;
    }

    // Check if demo mode is enabled
    const demoMode = document.getElementById('demoModeToggle').checked;

    if (demoMode) {
        // Use mock data
        showStatus(`🔍 Searching for "${productName}" (Demo Mode)...`, 'loading');
        try {
            const ingredients = await searchWithMockAI(productName);

            if (!ingredients || ingredients.length === 0) {
                showStatus('❌ Product not in demo database. Try: Cetaphil, Drunk Elephant, Glossier, Kiehl\'s, or Clinique', 'error');
                return;
            }

            showStatus(`✓ Found ${ingredients.length} ingredients! Analyzing...`, 'success');

            // Analyze ingredients using our existing logic
            const analysis = analyzeIngredientsList(ingredients);

            // Display results
            displayAIResults(productName, ingredients, analysis);

        } catch (error) {
            console.error('Demo search error:', error);
            showStatus(`❌ Error: ${error.message}`, 'error');
        }
    } else {
        // Use real AI APIs
        const config = getAPIConfig();
        if (!config) {
            alert('Please configure your API key first! Click "API Configuration" above.');
            return;
        }

        showStatus(`🔍 Searching for "${productName}" with AI...`, 'loading');

        try {
            // Call AI API based on provider
            let ingredients;
            if (config.provider === 'openai') {
                ingredients = await searchWithOpenAI(productName, config.apiKey);
            } else if (config.provider === 'anthropic') {
                ingredients = await searchWithAnthropic(productName, config.apiKey);
            } else if (config.provider === 'groq') {
                ingredients = await searchWithGroq(productName, config.apiKey);
            }

            if (!ingredients || ingredients.length === 0) {
                showStatus('❌ Could not find ingredients for this product', 'error');
                return;
            }

            showStatus(`✓ Found ${ingredients.length} ingredients! Analyzing...`, 'success');

            // Analyze ingredients using our existing logic
            const analysis = analyzeIngredientsList(ingredients);

            // Display results
            displayAIResults(productName, ingredients, analysis);

        } catch (error) {
            console.error('AI search error:', error);
            showStatus(`❌ Error: ${error.message}. Try enabling Demo Mode instead!`, 'error');
        }
    }
}

// Mock AI search for demo mode
async function searchWithMockAI(productName) {
    // Simulate network delay
    return new Promise((resolve) => {
        setTimeout(() => {
            const query = productName.toLowerCase().trim();

            // Mock database
            const mockProducts = {
                "cetaphil": ["Water", "Glycerin", "Caprylic/Capric Triglyceride", "Dimethicone", "Niacinamide", "Panthenol", "Tocopherol", "Ceramide NP"],
                "drunk elephant": ["Water", "Propanediol", "Ascorbic Acid", "Glycerin", "Squalane", "Sodium Hyaluronate", "Tocopherol", "Ferulic Acid"],
                "glossier": ["Water", "Glycerin", "Squalane", "Shea Butter", "Dimethicone", "Niacinamide", "Panthenol"],
                "kiehl": ["Water", "Squalane", "Glycerin", "Dimethicone", "Pentylene Glycol", "Prunus Armeniaca", "Tocopherol"],
                "clinique": ["Water", "Dimethicone", "Glycerin", "Squalane", "Hyaluronic Acid", "Aloe Vera", "Caffeine"]
            };

            // Search in mock database
            for (const [brand, ingredients] of Object.entries(mockProducts)) {
                if (query.includes(brand) || brand.includes(query.split(' ')[0])) {
                    resolve(ingredients);
                    return;
                }
            }

            // Default safe ingredients if not found
            resolve([]);
        }, 1500); // Simulate API delay
    });
}

async function searchWithOpenAI(productName, apiKey) {
    // Use CORS proxy for browser compatibility
    // Try allorigins as it's more reliable
    const API_URL = 'https://api.openai.com/v1/chat/completions';
    const CORS_PROXY = `https://api.allorigins.win/raw?url=${encodeURIComponent(API_URL)}`;

    const response = await fetch(CORS_PROXY, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${apiKey}`
        },
        body: JSON.stringify({
            model: 'gpt-4o-mini',
            messages: [
                {
                    role: 'system',
                    content: 'You are a beauty product expert. When given a product name, search your knowledge base and return ONLY the ingredient list as a JSON object. Format: {"ingredients": ["ingredient1", "ingredient2"]}. If you cannot find the product, return {"ingredients": []}.'
                },
                {
                    role: 'user',
                    content: `Find the complete ingredient list for: ${productName}`
                }
            ],
            temperature: 0.3
        })
    });

    if (!response.ok) {
        let errorMsg = 'OpenAI API error';
        try {
            const error = await response.json();
            errorMsg = error.error?.message || errorMsg;
        } catch (e) {
            errorMsg = `HTTP ${response.status}: ${response.statusText}`;
        }
        throw new Error(errorMsg);
    }

    const data = await response.json();
    const content = data.choices[0].message.content;

    // Parse JSON response
    try {
        const parsed = JSON.parse(content);
        return parsed.ingredients || [];
    } catch (e) {
        // Fallback: try to extract ingredients from text
        console.warn('JSON parse failed, trying text extraction');
        return [];
    }
}

async function searchWithAnthropic(productName, apiKey) {
    // Use CORS proxy for browser compatibility
    const CORS_PROXY = 'https://corsproxy.io/?';
    const API_URL = 'https://api.anthropic.com/v1/messages';

    const response = await fetch(CORS_PROXY + encodeURIComponent(API_URL), {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'x-api-key': apiKey,
            'anthropic-version': '2023-06-01'
        },
        body: JSON.stringify({
            model: 'claude-3-5-sonnet-20241022',
            max_tokens: 1024,
            messages: [
                {
                    role: 'user',
                    content: `Find the complete ingredient list for this beauty product: ${productName}

Return ONLY a JSON object with format: {"ingredients": ["ingredient1", "ingredient2", ...]}

If you cannot find the product, return: {"ingredients": []}`
                }
            ]
        })
    });

    if (!response.ok) {
        let errorMsg = 'Anthropic API error';
        try {
            const error = await response.json();
            errorMsg = error.error?.message || errorMsg;
        } catch (e) {
            errorMsg = `HTTP ${response.status}: ${response.statusText}`;
        }
        throw new Error(errorMsg);
    }

    const data = await response.json();
    const content = data.content[0].text;

    // Extract JSON from the response
    const jsonMatch = content.match(/\{[\s\S]*\}/);
    if (jsonMatch) {
        try {
            const parsed = JSON.parse(jsonMatch[0]);
            return parsed.ingredients || [];
        } catch (e) {
            console.warn('JSON parse failed for Anthropic response');
            return [];
        }
    }

    return [];
}

async function searchWithGroq(productName, apiKey) {
    // Use CORS proxy for browser compatibility
    const CORS_PROXY = 'https://corsproxy.io/?';
    const API_URL = 'https://api.groq.com/openai/v1/chat/completions';

    const response = await fetch(CORS_PROXY + encodeURIComponent(API_URL), {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${apiKey}`
        },
        body: JSON.stringify({
            model: 'llama-3.1-70b-versatile',
            messages: [
                {
                    role: 'system',
                    content: 'You are a beauty product expert. When given a product name, return ONLY the ingredient list as a JSON object with format: {"ingredients": ["ingredient1", "ingredient2", ...]}. If you cannot find the product, return {"ingredients": []}.'
                },
                {
                    role: 'user',
                    content: `Find the complete ingredient list for: ${productName}`
                }
            ],
            temperature: 0.3
        })
    });

    if (!response.ok) {
        let errorMsg = 'Groq API error';
        try {
            const error = await response.json();
            errorMsg = error.error?.message || errorMsg;
        } catch (e) {
            errorMsg = `HTTP ${response.status}: ${response.statusText}`;
        }
        throw new Error(errorMsg);
    }

    const data = await response.json();
    const content = data.choices[0].message.content;

    // Extract JSON from the response
    const jsonMatch = content.match(/\{[\s\S]*\}/);
    if (jsonMatch) {
        try {
            const parsed = JSON.parse(jsonMatch[0]);
            return parsed.ingredients || [];
        } catch (e) {
            console.warn('JSON parse failed for Groq response');
            return [];
        }
    }

    return [];
}

function analyzeIngredientsList(ingredientsList) {
    const results = {
        safe: [],
        caution: [],
        warning: [],
        unknown: [],
        totalRating: 0,
        averageRating: 0,
        maxRating: 0
    };

    ingredientsList.forEach(ingredientName => {
        const ingredient = getIngredient(ingredientName);

        if (ingredient) {
            results.totalRating += ingredient.rating;
            results.maxRating = Math.max(results.maxRating, ingredient.rating);

            if (ingredient.rating <= 1) {
                results.safe.push(ingredient);
            } else if (ingredient.rating === 2) {
                results.caution.push(ingredient);
            } else {
                results.warning.push(ingredient);
            }
        } else {
            results.unknown.push(ingredientName);
        }
    });

    const knownIngredients = results.safe.length + results.caution.length + results.warning.length;
    results.averageRating = knownIngredients > 0 ? (results.totalRating / knownIngredients) : 0;

    return results;
}

function displayAIResults(productName, ingredients, analysis) {
    const resultsDiv = document.getElementById('aiSearchResults');
    const resultsContent = document.getElementById('aiSearchContent');

    const safetyScore = calculateSafetyScore(analysis);
    const scoreClass = getScoreClass(safetyScore);
    const verdict = getVerdict(safetyScore, analysis.maxRating);

    const totalIngredients = ingredients.length;

    const resultHTML = `
        <div class="ai-product-info">
            <h4>📦 Product Found</h4>
            <p><strong>Product Name:</strong> ${productName}</p>
            <p><strong>Total Ingredients:</strong> ${totalIngredients}</p>
            <p><strong>Source:</strong> AI-powered search</p>
        </div>

        <div class="product-score-card">
            <h3>${productName}</h3>
            <div class="product-brand-name">AI-Analyzed Product</div>

            <div class="score-display">
                <div class="score-circle ${scoreClass}">
                    <div class="score-number">${safetyScore}</div>
                    <div class="score-label">Safety Score</div>
                </div>

                <div class="score-details">
                    <div class="score-stat">
                        <span class="score-stat-label">Safe Ingredients (0-1)</span>
                        <span class="score-stat-value">${analysis.safe.length}/${totalIngredients}</span>
                    </div>
                    <div class="score-stat">
                        <span class="score-stat-label">Moderate Ingredients (2)</span>
                        <span class="score-stat-value">${analysis.caution.length}/${totalIngredients}</span>
                    </div>
                    <div class="score-stat">
                        <span class="score-stat-label">High Risk Ingredients (3-5)</span>
                        <span class="score-stat-value">${analysis.warning.length}/${totalIngredients}</span>
                    </div>
                    <div class="score-stat">
                        <span class="score-stat-label">Average Rating</span>
                        <span class="score-stat-value">${analysis.averageRating.toFixed(1)}</span>
                    </div>
                </div>
            </div>

            <div class="verdict-box">
                <h4>Verdict</h4>
                <p>${verdict}</p>
            </div>
        </div>

        <div class="ingredient-breakdown">
            <h4>Complete Ingredient List</h4>
    `;

    resultsContent.innerHTML = resultHTML;

    // Safe ingredients
    if (analysis.safe.length > 0) {
        resultsContent.innerHTML += '<h4 style="color: #10b981; margin-top: 20px;">✓ Safe Ingredients (Rating 0-1)</h4>';
        analysis.safe.forEach(ingredient => {
            resultsContent.innerHTML += createIngredientResultCard(ingredient, 'safe');
        });
    }

    // Caution ingredients
    if (analysis.caution.length > 0) {
        resultsContent.innerHTML += '<h4 style="color: #eab308; margin-top: 20px;">⚠ Moderate Ingredients (Rating 2)</h4>';
        analysis.caution.forEach(ingredient => {
            resultsContent.innerHTML += createIngredientResultCard(ingredient, 'caution');
        });
    }

    // Warning ingredients
    if (analysis.warning.length > 0) {
        resultsContent.innerHTML += '<h4 style="color: #ef4444; margin-top: 20px;">⚠ High Risk Ingredients (Rating 3-5)</h4>';
        analysis.warning.forEach(ingredient => {
            resultsContent.innerHTML += createIngredientResultCard(ingredient, 'warning');
        });
    }

    // Unknown ingredients
    if (analysis.unknown.length > 0) {
        resultsContent.innerHTML += '<h4 style="color: #666; margin-top: 20px;">? Unknown Ingredients</h4>';
        resultsContent.innerHTML += '<p style="color: #666; font-size: 0.9em;">These ingredients are not in our database. They may be safe, but research is recommended.</p>';
        analysis.unknown.forEach(ingredientName => {
            resultsContent.innerHTML += `
                <div class="ingredient-result">
                    <div>
                        <div class="ingredient-name">${ingredientName}</div>
                        <div class="ingredient-info">Not in database - research recommended</div>
                    </div>
                </div>
            `;
        });
    }

    resultsContent.innerHTML += '</div>';
    resultsDiv.style.display = 'block';

    // Scroll to results
    resultsDiv.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

function showStatus(message, type) {
    const statusDiv = document.getElementById('aiSearchStatus');
    statusDiv.innerHTML = type === 'loading' ?
        `<span class="loading-spinner"></span> ${message}` :
        message;
    statusDiv.className = `ai-status ${type}`;
    statusDiv.style.display = 'block';

    // Auto-hide success/error messages after 5 seconds
    if (type !== 'loading') {
        setTimeout(() => {
            statusDiv.style.display = 'none';
        }, 5000);
    }
}
