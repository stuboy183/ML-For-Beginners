// Database of beauty products with their ingredients
// Products are categorized and rated based on their comedogenic potential

const productsDatabase = [
    // MOISTURIZERS
    {
        name: "CeraVe Moisturizing Cream",
        brand: "CeraVe",
        category: "moisturizer",
        rating: 0,
        description: "Non-comedogenic moisturizer with ceramides",
        keyIngredients: [
            "Water",
            "Glycerin",
            "Ceramides",
            "Hyaluronic Acid",
            "Petrolatum",
            "Dimethicone"
        ],
        price: "$15-20",
        bestFor: "All skin types, especially sensitive and acne-prone"
    },
    {
        name: "Neutrogena Hydro Boost Water Gel",
        brand: "Neutrogena",
        category: "moisturizer",
        rating: 0,
        description: "Oil-free gel moisturizer with hyaluronic acid",
        keyIngredients: [
            "Water",
            "Dimethicone",
            "Glycerin",
            "Hyaluronic Acid",
            "Ceramides"
        ],
        price: "$15-20",
        bestFor: "Oily and combination skin"
    },
    {
        name: "La Roche-Posay Toleriane Double Repair Face Moisturizer",
        brand: "La Roche-Posay",
        category: "moisturizer",
        rating: 0,
        description: "Dermatologist-tested, non-comedogenic",
        keyIngredients: [
            "Water",
            "Glycerin",
            "Ceramides",
            "Niacinamide",
            "Squalane"
        ],
        price: "$20-25",
        bestFor: "Sensitive, acne-prone skin"
    },
    {
        name: "Clinique Dramatically Different Moisturizing Gel",
        brand: "Clinique",
        category: "moisturizer",
        rating: 0,
        description: "Oil-free, lightweight gel moisturizer",
        keyIngredients: [
            "Water",
            "Dimethicone",
            "Glycerin",
            "Hyaluronic Acid"
        ],
        price: "$30-35",
        bestFor: "Oily and combination skin"
    },
    {
        name: "Aveeno Clear Complexion Moisturizer",
        brand: "Aveeno",
        category: "moisturizer",
        rating: 0,
        description: "Contains salicylic acid for acne prevention",
        keyIngredients: [
            "Water",
            "Glycerin",
            "Salicylic Acid",
            "Dimethicone"
        ],
        price: "$12-15",
        bestFor: "Acne-prone skin"
    },

    // CLEANSERS
    {
        name: "CeraVe Foaming Facial Cleanser",
        brand: "CeraVe",
        category: "cleanser",
        rating: 0,
        description: "Gentle foaming cleanser for normal to oily skin",
        keyIngredients: [
            "Water",
            "Glycerin",
            "Ceramides",
            "Niacinamide",
            "Hyaluronic Acid"
        ],
        price: "$12-15",
        bestFor: "Normal to oily, acne-prone skin"
    },
    {
        name: "La Roche-Posay Toleriane Hydrating Gentle Cleanser",
        brand: "La Roche-Posay",
        category: "cleanser",
        rating: 0,
        description: "Non-foaming, gentle cleanser",
        keyIngredients: [
            "Water",
            "Glycerin",
            "Ceramides",
            "Niacinamide"
        ],
        price: "$15-18",
        bestFor: "Sensitive, dry, and acne-prone skin"
    },
    {
        name: "Neutrogena Oil-Free Acne Wash",
        brand: "Neutrogena",
        category: "cleanser",
        rating: 0,
        description: "Salicylic acid cleanser for acne",
        keyIngredients: [
            "Water",
            "Salicylic Acid",
            "Glycerin"
        ],
        price: "$7-10",
        bestFor: "Acne-prone, oily skin"
    },
    {
        name: "Vanicream Gentle Facial Cleanser",
        brand: "Vanicream",
        category: "cleanser",
        rating: 0,
        description: "Free of dyes, fragrance, parabens",
        keyIngredients: [
            "Water",
            "Glycerin",
            "Ceramides"
        ],
        price: "$10-12",
        bestFor: "Sensitive, acne-prone skin"
    },

    // SERUMS
    {
        name: "The Ordinary Niacinamide 10% + Zinc 1%",
        brand: "The Ordinary",
        category: "serum",
        rating: 0,
        description: "Reduces appearance of blemishes and pores",
        keyIngredients: [
            "Water",
            "Niacinamide",
            "Zinc Oxide",
            "Hyaluronic Acid"
        ],
        price: "$6-8",
        bestFor: "Acne-prone, oily skin"
    },
    {
        name: "Paula's Choice 2% BHA Liquid Exfoliant",
        brand: "Paula's Choice",
        category: "serum",
        rating: 0,
        description: "Salicylic acid treatment for acne and blackheads",
        keyIngredients: [
            "Water",
            "Salicylic Acid",
            "Glycerin",
            "Green Tea Extract"
        ],
        price: "$30-35",
        bestFor: "Acne-prone, textured skin"
    },
    {
        name: "The Ordinary Hyaluronic Acid 2% + B5",
        brand: "The Ordinary",
        category: "serum",
        rating: 0,
        description: "Intense hydration serum",
        keyIngredients: [
            "Water",
            "Hyaluronic Acid",
            "Panthenol",
            "Glycerin"
        ],
        price: "$7-9",
        bestFor: "All skin types, dehydrated skin"
    },
    {
        name: "Skin Aqua UV Super Moisture Gel",
        brand: "Skin Aqua",
        category: "serum",
        rating: 0,
        description: "Lightweight hydrating serum",
        keyIngredients: [
            "Water",
            "Hyaluronic Acid",
            "Glycerin"
        ],
        price: "$12-15",
        bestFor: "All skin types"
    },

    // SUNSCREENS
    {
        name: "EltaMD UV Clear Broad-Spectrum SPF 46",
        brand: "EltaMD",
        category: "sunscreen",
        rating: 0,
        description: "Oil-free sunscreen with niacinamide",
        keyIngredients: [
            "Zinc Oxide",
            "Niacinamide",
            "Hyaluronic Acid",
            "Water"
        ],
        price: "$35-40",
        bestFor: "Acne-prone, sensitive skin"
    },
    {
        name: "La Roche-Posay Anthelios Mineral Sunscreen SPF 50",
        brand: "La Roche-Posay",
        category: "sunscreen",
        rating: 0,
        description: "100% mineral sunscreen",
        keyIngredients: [
            "Zinc Oxide",
            "Titanium Dioxide",
            "Water",
            "Glycerin"
        ],
        price: "$35-40",
        bestFor: "Sensitive, acne-prone skin"
    },
    {
        name: "CeraVe Ultra-Light Moisturizing Lotion SPF 30",
        brand: "CeraVe",
        category: "sunscreen",
        rating: 0,
        description: "Lightweight sunscreen with ceramides",
        keyIngredients: [
            "Water",
            "Glycerin",
            "Niacinamide",
            "Ceramides",
            "Zinc Oxide"
        ],
        price: "$15-18",
        bestFor: "All skin types"
    },
    {
        name: "Neutrogena Clear Face Liquid Lotion SPF 55",
        brand: "Neutrogena",
        category: "sunscreen",
        rating: 0,
        description: "Oil-free, won't cause breakouts",
        keyIngredients: [
            "Water",
            "Glycerin",
            "Dimethicone"
        ],
        price: "$10-12",
        bestFor: "Acne-prone, oily skin"
    },

    // MAKEUP
    {
        name: "Neutrogena SkinClearing Oil-Free Makeup",
        brand: "Neutrogena",
        category: "makeup",
        rating: 0,
        description: "Foundation with salicylic acid",
        keyIngredients: [
            "Water",
            "Salicylic Acid",
            "Dimethicone",
            "Glycerin"
        ],
        price: "$12-15",
        bestFor: "Acne-prone skin"
    },
    {
        name: "IT Cosmetics CC+ Cream with SPF 50+",
        brand: "IT Cosmetics",
        category: "makeup",
        rating: 1,
        description: "Full coverage with skincare benefits",
        keyIngredients: [
            "Water",
            "Titanium Dioxide",
            "Niacinamide",
            "Hyaluronic Acid",
            "Peptides"
        ],
        price: "$40-45",
        bestFor: "All skin types"
    },
    {
        name: "BareMinerals Original Foundation",
        brand: "BareMinerals",
        category: "makeup",
        rating: 0,
        description: "Mineral powder foundation",
        keyIngredients: [
            "Titanium Dioxide",
            "Zinc Oxide"
        ],
        price: "$30-35",
        bestFor: "Acne-prone, sensitive skin"
    },
    {
        name: "Glossier Perfecting Skin Tint",
        brand: "Glossier",
        category: "makeup",
        rating: 0,
        description: "Lightweight, breathable coverage",
        keyIngredients: [
            "Water",
            "Glycerin",
            "Titanium Dioxide"
        ],
        price: "$26-28",
        bestFor: "All skin types, light coverage"
    },

    // PRODUCTS TO AVOID (High Comedogenic Ingredients)
    {
        name: "Traditional Coconut Oil",
        brand: "Various",
        category: "moisturizer",
        rating: 4,
        description: "Pure coconut oil - highly comedogenic",
        keyIngredients: [
            "Coconut Oil"
        ],
        price: "Varies",
        bestFor: "Not recommended for acne-prone skin"
    },
    {
        name: "Heavy Cocoa Butter Creams",
        brand: "Various",
        category: "moisturizer",
        rating: 4,
        description: "Rich butter - may clog pores",
        keyIngredients: [
            "Cocoa Butter"
        ],
        price: "Varies",
        bestFor: "Body use only, avoid face"
    }
];

// Helper functions for product database

// Search products by name or brand
function searchProducts(query) {
    const lowerQuery = query.toLowerCase().trim();
    return productsDatabase.filter(product =>
        product.name.toLowerCase().includes(lowerQuery) ||
        product.brand.toLowerCase().includes(lowerQuery)
    );
}

// Filter products by category
function filterProductsByCategory(category) {
    if (category === 'all') return productsDatabase;
    return productsDatabase.filter(product =>
        product.category === category
    );
}

// Filter products that don't contain specific ingredients
function filterProductsWithoutIngredients(ingredientsToAvoid) {
    if (!ingredientsToAvoid || ingredientsToAvoid.length === 0) {
        return productsDatabase;
    }

    return productsDatabase.filter(product => {
        const productIngredients = product.keyIngredients.map(i => i.toLowerCase());
        return !ingredientsToAvoid.some(avoid =>
            productIngredients.some(ing => ing.toLowerCase().includes(avoid.toLowerCase()))
        );
    });
}

// Get safe products (rating 0-2)
function getSafeProducts() {
    return productsDatabase.filter(product => product.rating <= 2);
}

// Get products by rating
function getProductsByRating(rating) {
    return productsDatabase.filter(product => product.rating === rating);
}

// Get recommended products for acne-prone skin
function getAcneProneRecommendations() {
    return productsDatabase.filter(product =>
        product.rating === 0 &&
        product.bestFor.toLowerCase().includes('acne-prone')
    );
}
