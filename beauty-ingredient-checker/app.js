// Main application logic for Beauty Ingredient Checker

// State management
let selectedAvoidIngredients = [];

// DOM Elements
const checkButton = document.getElementById('checkButton');
const ingredientInput = document.getElementById('ingredientInput');
const resultsDiv = document.getElementById('results');
const resultsContent = document.getElementById('resultsContent');
const ingredientSearch = document.getElementById('ingredientSearch');
const safeIngredientsList = document.getElementById('safeIngredientsList');
const productSearch = document.getElementById('productSearch');
const categoryFilter = document.getElementById('categoryFilter');
const productsList = document.getElementById('productsList');
const avoidButtons = document.querySelectorAll('.avoid-btn');

// Initialize app
document.addEventListener('DOMContentLoaded', function() {
    setupTabs();
    setupIngredientChecker();
    setupSafeIngredientsList();
    setupProductFinder();

    // Initial render
    displaySafeIngredients();
    displayProducts();
});

// Tab switching functionality
function setupTabs() {
    const tabButtons = document.querySelectorAll('.tab-button');
    const tabContents = document.querySelectorAll('.tab-content');

    tabButtons.forEach(button => {
        button.addEventListener('click', () => {
            // Remove active class from all tabs and contents
            tabButtons.forEach(btn => btn.classList.remove('active'));
            tabContents.forEach(content => content.classList.remove('active'));

            // Add active class to clicked tab and corresponding content
            button.classList.add('active');
            const tabId = button.getAttribute('data-tab');
            document.getElementById(tabId).classList.add('active');
        });
    });
}

// Ingredient Checker functionality
function setupIngredientChecker() {
    checkButton.addEventListener('click', checkIngredients);
}

function checkIngredients() {
    const input = ingredientInput.value.trim();

    if (!input) {
        alert('Please enter some ingredients to check!');
        return;
    }

    // Parse ingredients (split by comma, newline, or semicolon)
    const ingredientsList = input
        .split(/[,;\n]/)
        .map(i => i.trim())
        .filter(i => i.length > 0);

    // Analyze each ingredient
    const results = analyzeIngredients(ingredientsList);

    // Display results
    displayResults(results);
}

function analyzeIngredients(ingredientsList) {
    const results = {
        safe: [],
        caution: [],
        warning: [],
        unknown: []
    };

    ingredientsList.forEach(ingredientName => {
        const ingredient = getIngredient(ingredientName);

        if (ingredient) {
            if (ingredient.rating <= 1) {
                results.safe.push(ingredient);
            } else if (ingredient.rating <= 2) {
                results.caution.push(ingredient);
            } else {
                results.warning.push(ingredient);
            }
        } else {
            results.unknown.push(ingredientName);
        }
    });

    return results;
}

function displayResults(results) {
    resultsContent.innerHTML = '';

    // Summary
    const totalChecked = results.safe.length + results.caution.length +
                        results.warning.length + results.unknown.length;

    const summaryHTML = `
        <div class="summary-box">
            <h4>Summary</h4>
            <div class="summary-stats">
                <div class="stat-item">
                    <div class="stat-number">${totalChecked}</div>
                    <div class="stat-label">Ingredients Checked</div>
                </div>
                <div class="stat-item">
                    <div class="stat-number">${results.safe.length}</div>
                    <div class="stat-label">Safe (0-1)</div>
                </div>
                <div class="stat-item">
                    <div class="stat-number">${results.caution.length}</div>
                    <div class="stat-label">Moderate (2)</div>
                </div>
                <div class="stat-item">
                    <div class="stat-number">${results.warning.length}</div>
                    <div class="stat-label">High Risk (3-5)</div>
                </div>
            </div>
        </div>
    `;

    resultsContent.innerHTML = summaryHTML;

    // Safe ingredients
    if (results.safe.length > 0) {
        resultsContent.innerHTML += '<h4 style="color: #10b981; margin-top: 20px;">✓ Safe Ingredients</h4>';
        results.safe.forEach(ingredient => {
            resultsContent.innerHTML += createIngredientResultCard(ingredient, 'safe');
        });
    }

    // Caution ingredients
    if (results.caution.length > 0) {
        resultsContent.innerHTML += '<h4 style="color: #eab308; margin-top: 20px;">⚠ Use with Caution</h4>';
        results.caution.forEach(ingredient => {
            resultsContent.innerHTML += createIngredientResultCard(ingredient, 'caution');
        });
    }

    // Warning ingredients
    if (results.warning.length > 0) {
        resultsContent.innerHTML += '<h4 style="color: #ef4444; margin-top: 20px;">⚠ High Comedogenic Risk</h4>';
        results.warning.forEach(ingredient => {
            resultsContent.innerHTML += createIngredientResultCard(ingredient, 'warning');
        });
    }

    // Unknown ingredients
    if (results.unknown.length > 0) {
        resultsContent.innerHTML += '<h4 style="color: #666; margin-top: 20px;">? Unknown Ingredients</h4>';
        resultsContent.innerHTML += '<p style="color: #666; margin-bottom: 10px;">These ingredients are not in our database. Research recommended.</p>';
        results.unknown.forEach(ingredientName => {
            resultsContent.innerHTML += `
                <div class="ingredient-result">
                    <div>
                        <div class="ingredient-name">${ingredientName}</div>
                        <div class="ingredient-info">Not found in database</div>
                    </div>
                </div>
            `;
        });
    }

    resultsDiv.style.display = 'block';
}

function createIngredientResultCard(ingredient, type) {
    return `
        <div class="ingredient-result ${type}">
            <div>
                <div class="ingredient-name">${ingredient.name}</div>
                <div class="ingredient-info">${ingredient.benefits}</div>
            </div>
            <div>
                <span class="rating-badge rating-${ingredient.rating}">${ingredient.rating}</span>
            </div>
        </div>
    `;
}

// Safe Ingredients List functionality
function setupSafeIngredientsList() {
    ingredientSearch.addEventListener('input', displaySafeIngredients);

    // Rating filters
    document.getElementById('filterRating0').addEventListener('change', displaySafeIngredients);
    document.getElementById('filterRating1').addEventListener('change', displaySafeIngredients);
    document.getElementById('filterRating2').addEventListener('change', displaySafeIngredients);
}

function displaySafeIngredients() {
    const searchQuery = ingredientSearch.value.toLowerCase();
    const showRating0 = document.getElementById('filterRating0').checked;
    const showRating1 = document.getElementById('filterRating1').checked;
    const showRating2 = document.getElementById('filterRating2').checked;

    let ingredients = ingredientsDatabase.filter(ingredient => {
        // Filter by rating
        const ratingMatch = (
            (showRating0 && ingredient.rating === 0) ||
            (showRating1 && ingredient.rating === 1) ||
            (showRating2 && ingredient.rating === 2)
        );

        // Filter by search query
        const searchMatch = ingredient.name.toLowerCase().includes(searchQuery) ||
                          ingredient.benefits.toLowerCase().includes(searchQuery);

        return ratingMatch && searchMatch;
    });

    // Sort by rating
    ingredients.sort((a, b) => a.rating - b.rating);

    // Display ingredients
    safeIngredientsList.innerHTML = '';

    if (ingredients.length === 0) {
        safeIngredientsList.innerHTML = '<p style="grid-column: 1/-1; text-align: center; color: #666;">No ingredients found matching your criteria.</p>';
        return;
    }

    ingredients.forEach(ingredient => {
        safeIngredientsList.innerHTML += createIngredientCard(ingredient);
    });
}

function createIngredientCard(ingredient) {
    return `
        <div class="ingredient-card">
            <h4>${ingredient.name}</h4>
            <div class="rating">
                <span class="rating-badge rating-${ingredient.rating}">${ingredient.rating}</span>
            </div>
            <div class="benefits">${ingredient.benefits}</div>
        </div>
    `;
}

// Product Finder functionality
function setupProductFinder() {
    productSearch.addEventListener('input', displayProducts);
    categoryFilter.addEventListener('change', displayProducts);

    // Avoid ingredient buttons
    avoidButtons.forEach(button => {
        button.addEventListener('click', function() {
            this.classList.toggle('active');
            const ingredient = this.getAttribute('data-ingredient');

            if (this.classList.contains('active')) {
                selectedAvoidIngredients.push(ingredient);
            } else {
                selectedAvoidIngredients = selectedAvoidIngredients.filter(i => i !== ingredient);
            }

            displayProducts();
        });
    });
}

function displayProducts() {
    const searchQuery = productSearch.value.toLowerCase();
    const category = categoryFilter.value;

    let products = productsDatabase;

    // Filter by category
    if (category !== 'all') {
        products = products.filter(p => p.category === category);
    }

    // Filter by search query
    if (searchQuery) {
        products = products.filter(p =>
            p.name.toLowerCase().includes(searchQuery) ||
            p.brand.toLowerCase().includes(searchQuery) ||
            p.description.toLowerCase().includes(searchQuery)
        );
    }

    // Filter by ingredients to avoid
    if (selectedAvoidIngredients.length > 0) {
        products = products.filter(product => {
            const productIngredients = product.keyIngredients.map(i => i.toLowerCase());
            return !selectedAvoidIngredients.some(avoid =>
                productIngredients.some(ing => ing.toLowerCase().includes(avoid.toLowerCase()))
            );
        });
    }

    // Filter to show only safe products (rating 0-2)
    products = products.filter(p => p.rating <= 2);

    // Display products
    productsList.innerHTML = '';

    if (products.length === 0) {
        productsList.innerHTML = '<p style="grid-column: 1/-1; text-align: center; color: #666;">No products found matching your criteria.</p>';
        return;
    }

    products.forEach(product => {
        productsList.innerHTML += createProductCard(product);
    });
}

function createProductCard(product) {
    const ingredientsList = product.keyIngredients
        .map(ing => `<li>${ing}</li>`)
        .join('');

    return `
        <div class="product-card">
            <h4>${product.name}</h4>
            <div class="product-brand">${product.brand}</div>
            <div class="product-category">${product.category}</div>
            <div class="product-rating">
                <span class="rating-badge rating-${product.rating}">${product.rating}</span>
                <span>Comedogenic Rating</span>
            </div>
            <p style="margin: 10px 0; color: #666;">${product.description}</p>
            <p style="font-weight: bold; color: #764ba2;">Price: ${product.price}</p>
            <p style="font-size: 0.9em; color: #666;"><strong>Best for:</strong> ${product.bestFor}</p>
            <div class="product-ingredients">
                <h5>Key Ingredients:</h5>
                <ul>${ingredientsList}</ul>
            </div>
        </div>
    `;
}

// Utility functions
function fuzzyMatchIngredient(searchTerm) {
    const lowerSearch = searchTerm.toLowerCase().trim();

    // First try exact match
    let match = ingredientsDatabase.find(i => i.name.toLowerCase() === lowerSearch);
    if (match) return match;

    // Then try partial match
    match = ingredientsDatabase.find(i => i.name.toLowerCase().includes(lowerSearch));
    if (match) return match;

    // Finally try if search term is contained in any ingredient name
    match = ingredientsDatabase.find(i => lowerSearch.includes(i.name.toLowerCase()));
    return match;
}

// Export functions for external use if needed
window.checkIngredientSafety = function(ingredientName) {
    const ingredient = getIngredient(ingredientName);
    if (ingredient) {
        return {
            found: true,
            ingredient: ingredient,
            isSafe: ingredient.rating <= 2
        };
    }
    return { found: false };
};
