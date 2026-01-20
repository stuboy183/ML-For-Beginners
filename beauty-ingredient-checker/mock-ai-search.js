// Mock AI Search - Demo Version
// This demonstrates the feature without requiring actual AI API calls

// Simulated product database with ingredients
const mockProductDatabase = {
    "cetaphil daily facial moisturizer": {
        ingredients: ["Water", "Glycerin", "Caprylic/Capric Triglyceride", "Dimethicone", "Niacinamide", "Panthenol", "Tocopherol", "Ceramide NP"]
    },
    "drunk elephant c-firma day serum": {
        ingredients: ["Water", "Propanediol", "Ascorbic Acid", "Glycerin", "Squalane", "Sodium Hyaluronate", "Tocopherol", "Ferulic Acid"]
    },
    "glossier priming moisturizer rich": {
        ingredients: ["Water", "Glycerin", "Squalane", "Shea Butter", "Dimethicone", "Niacinamide", "Panthenol"]
    },
    "kiehl's ultra facial cream": {
        ingredients: ["Water", "Squalane", "Glycerin", "Dimethicone", "Pentylene Glycol", "Prunus Armeniaca", "Tocopherol"]
    },
    "clinique moisture surge": {
        ingredients: ["Water", "Dimethicone", "Glycerin", "Squalane", "Hyaluronic Acid", "Aloe Vera", "Caffeine"]
    }
};

// Replace the real AI search functions with mock versions
async function searchWithOpenAIMock(productName) {
    return searchMockDatabase(productName);
}

async function searchWithAnthropicMock(productName) {
    return searchMockDatabase(productName);
}

async function searchWithGroqMock(productName) {
    return searchMockDatabase(productName);
}

function searchMockDatabase(productName) {
    // Simulate network delay
    return new Promise((resolve) => {
        setTimeout(() => {
            const query = productName.toLowerCase().trim();

            // Search in mock database
            for (const [product, data] of Object.entries(mockProductDatabase)) {
                if (product.includes(query) || query.includes(product.split(' ')[0])) {
                    resolve(data.ingredients);
                    return;
                }
            }

            // If not found, generate realistic mock data
            resolve([
                "Water",
                "Glycerin",
                "Dimethicone",
                "Niacinamide",
                "Hyaluronic Acid",
                "Squalane",
                "Panthenol",
                "Ceramides"
            ]);
        }, 1500); // Simulate API delay
    });
}

// Export for use
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        searchWithOpenAIMock,
        searchWithAnthropicMock,
        searchWithGroqMock
    };
}
