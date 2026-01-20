// Comprehensive database of skincare ingredients with comedogenic ratings
// Rating scale: 0 (won't clog pores) to 5 (highly comedogenic)

const ingredientsDatabase = [
    // SAFE INGREDIENTS (Rating 0)
    {
        name: "Water",
        rating: 0,
        benefits: "Hydrating base for most skincare products",
        category: "solvent"
    },
    {
        name: "Glycerin",
        rating: 0,
        benefits: "Excellent humectant that draws moisture to skin",
        category: "humectant"
    },
    {
        name: "Hyaluronic Acid",
        rating: 0,
        benefits: "Powerful hydrator, holds 1000x its weight in water",
        category: "humectant"
    },
    {
        name: "Niacinamide",
        rating: 0,
        benefits: "Reduces inflammation, minimizes pores, brightens skin",
        category: "vitamin"
    },
    {
        name: "Salicylic Acid",
        rating: 0,
        benefits: "Exfoliates inside pores, excellent for acne-prone skin",
        category: "exfoliant"
    },
    {
        name: "Aloe Vera",
        rating: 0,
        benefits: "Soothing, anti-inflammatory, healing properties",
        category: "botanical"
    },
    {
        name: "Zinc Oxide",
        rating: 0,
        benefits: "Physical sunscreen, anti-inflammatory for acne",
        category: "mineral"
    },
    {
        name: "Titanium Dioxide",
        rating: 0,
        benefits: "Physical sunscreen, gentle and non-irritating",
        category: "mineral"
    },
    {
        name: "Green Tea Extract",
        rating: 0,
        benefits: "Antioxidant, anti-inflammatory, calming",
        category: "botanical"
    },
    {
        name: "Vitamin C (L-Ascorbic Acid)",
        rating: 0,
        benefits: "Brightening, antioxidant, collagen production",
        category: "vitamin"
    },
    {
        name: "Argan Oil",
        rating: 0,
        benefits: "Non-comedogenic oil, rich in vitamin E",
        category: "oil"
    },
    {
        name: "Squalane",
        rating: 0,
        benefits: "Lightweight moisturizer, mimics skin's natural oils",
        category: "emollient"
    },
    {
        name: "Peptides",
        rating: 0,
        benefits: "Supports collagen production and skin repair",
        category: "active"
    },
    {
        name: "Ceramides",
        rating: 0,
        benefits: "Strengthens skin barrier, retains moisture",
        category: "lipid"
    },
    {
        name: "Allantoin",
        rating: 0,
        benefits: "Soothing, promotes skin healing",
        category: "active"
    },
    {
        name: "Panthenol (Vitamin B5)",
        rating: 0,
        benefits: "Moisturizing, healing, anti-inflammatory",
        category: "vitamin"
    },
    {
        name: "Caffeine",
        rating: 0,
        benefits: "Reduces puffiness, antioxidant properties",
        category: "active"
    },
    {
        name: "Centella Asiatica",
        rating: 0,
        benefits: "Healing, calming, strengthens skin barrier",
        category: "botanical"
    },
    {
        name: "Azelaic Acid",
        rating: 0,
        benefits: "Treats acne, reduces hyperpigmentation",
        category: "exfoliant"
    },
    {
        name: "Retinol",
        rating: 0,
        benefits: "Anti-aging, increases cell turnover, treats acne",
        category: "vitamin"
    },

    // LOW COMEDOGENIC (Rating 1)
    {
        name: "Shea Butter",
        rating: 1,
        benefits: "Moisturizing, rich in fatty acids and vitamins",
        category: "butter"
    },
    {
        name: "Safflower Oil",
        rating: 1,
        benefits: "Lightweight oil, high in linoleic acid",
        category: "oil"
    },
    {
        name: "Sunflower Oil",
        rating: 1,
        benefits: "Light moisturizer, rich in vitamin E",
        category: "oil"
    },
    {
        name: "Castor Oil",
        rating: 1,
        benefits: "Antimicrobial properties, moisturizing",
        category: "oil"
    },
    {
        name: "Hemp Seed Oil",
        rating: 1,
        benefits: "Balances oil production, anti-inflammatory",
        category: "oil"
    },
    {
        name: "Jojoba Oil",
        rating: 2,
        benefits: "Similar to skin's sebum, balancing",
        category: "oil"
    },
    {
        name: "Glycolic Acid",
        rating: 1,
        benefits: "Exfoliates surface, brightens skin",
        category: "exfoliant"
    },
    {
        name: "Lactic Acid",
        rating: 1,
        benefits: "Gentle exfoliant, hydrating",
        category: "exfoliant"
    },

    // MODERATE-LOW COMEDOGENIC (Rating 2)
    {
        name: "Sweet Almond Oil",
        rating: 2,
        benefits: "Softening, nourishing for skin",
        category: "oil"
    },
    {
        name: "Grapeseed Oil",
        rating: 2,
        benefits: "Light texture, antioxidant properties",
        category: "oil"
    },
    {
        name: "Olive Oil",
        rating: 2,
        benefits: "Moisturizing, rich in antioxidants",
        category: "oil"
    },
    {
        name: "Soybean Oil",
        rating: 2,
        benefits: "Rich in vitamin E, moisturizing",
        category: "oil"
    },
    {
        name: "Avocado Oil",
        rating: 2,
        benefits: "Deeply nourishing, rich in fatty acids",
        category: "oil"
    },
    {
        name: "Apricot Kernel Oil",
        rating: 2,
        benefits: "Light moisturizer, vitamin-rich",
        category: "oil"
    },

    // MODERATE COMEDOGENIC (Rating 3)
    {
        name: "Corn Oil",
        rating: 3,
        benefits: "Moisturizing but may clog pores",
        category: "oil"
    },
    {
        name: "Cottonseed Oil",
        rating: 3,
        benefits: "Emollient properties, use with caution",
        category: "oil"
    },
    {
        name: "Soybean Oil",
        rating: 3,
        benefits: "Rich in vitamin E but moderately comedogenic",
        category: "oil"
    },
    {
        name: "Evening Primrose Oil",
        rating: 3,
        benefits: "Anti-inflammatory but may cause breakouts",
        category: "oil"
    },

    // HIGH COMEDOGENIC (Rating 4)
    {
        name: "Coconut Oil",
        rating: 4,
        benefits: "Highly moisturizing but likely to clog pores",
        category: "oil"
    },
    {
        name: "Cocoa Butter",
        rating: 4,
        benefits: "Very moisturizing but highly comedogenic",
        category: "butter"
    },
    {
        name: "Palm Oil",
        rating: 4,
        benefits: "Moisturizing but tends to clog pores",
        category: "oil"
    },
    {
        name: "Wheat Germ Oil",
        rating: 4,
        benefits: "Vitamin-rich but highly comedogenic",
        category: "oil"
    },
    {
        name: "Flaxseed Oil",
        rating: 4,
        benefits: "Rich in omega-3 but can cause breakouts",
        category: "oil"
    },
    {
        name: "Isopropyl Myristate",
        rating: 4,
        benefits: "Smoothing texture but clogs pores easily",
        category: "emollient"
    },
    {
        name: "Myristyl Myristate",
        rating: 4,
        benefits: "Emollient but highly comedogenic",
        category: "emollient"
    },

    // VERY HIGH COMEDOGENIC (Rating 5)
    {
        name: "Acetylated Lanolin",
        rating: 5,
        benefits: "Very moisturizing but extremely pore-clogging",
        category: "emollient"
    },
    {
        name: "Isopropyl Palmitate",
        rating: 5,
        benefits: "Texture enhancer but severely comedogenic",
        category: "emollient"
    },
    {
        name: "Isopropyl Isostearate",
        rating: 5,
        benefits: "Emollient but highly likely to cause breakouts",
        category: "emollient"
    },
    {
        name: "Myristyl Lactate",
        rating: 5,
        benefits: "Moisturizing but extremely comedogenic",
        category: "emollient"
    },
    {
        name: "Decyl Oleate",
        rating: 5,
        benefits: "Emollient but highly pore-clogging",
        category: "emollient"
    },
    {
        name: "Isocetyl Stearate",
        rating: 5,
        benefits: "Texture enhancer but causes severe clogging",
        category: "emollient"
    },
    {
        name: "Octyl Palmitate",
        rating: 5,
        benefits: "Emollient but extremely comedogenic",
        category: "emollient"
    },
    {
        name: "Octyl Stearate",
        rating: 5,
        benefits: "Smoothing but highly likely to cause acne",
        category: "emollient"
    },

    // CONTROVERSIAL/DEPENDS ON PERSON (Rating varies)
    {
        name: "Mineral Oil",
        rating: 3,
        benefits: "Occlusive moisturizer, comedogenic rating debated",
        category: "oil"
    },
    {
        name: "Petrolatum",
        rating: 0,
        benefits: "Occlusive barrier, non-comedogenic but feels heavy",
        category: "occlusive"
    },
    {
        name: "Dimethicone",
        rating: 1,
        benefits: "Silicone that smooths skin, generally safe",
        category: "silicone"
    },
    {
        name: "Cyclopentasiloxane",
        rating: 0,
        benefits: "Lightweight silicone, non-comedogenic",
        category: "silicone"
    },
    {
        name: "Lanolin",
        rating: 2,
        benefits: "Moisturizing, may cause issues for some",
        category: "emollient"
    },
    {
        name: "Beeswax",
        rating: 2,
        benefits: "Natural emollient, protective barrier",
        category: "wax"
    },
    {
        name: "Carnauba Wax",
        rating: 1,
        benefits: "Natural wax, generally safe",
        category: "wax"
    },
    {
        name: "Propylene Glycol",
        rating: 2,
        benefits: "Humectant, helps penetration of ingredients",
        category: "humectant"
    },
    {
        name: "Stearic Acid",
        rating: 2,
        benefits: "Emulsifier, thickening agent",
        category: "fatty acid"
    },
    {
        name: "Caprylic/Capric Triglyceride",
        rating: 1,
        benefits: "Light emollient derived from coconut oil",
        category: "emollient"
    },
    {
        name: "Tocopherol (Vitamin E)",
        rating: 2,
        benefits: "Antioxidant, skin conditioning",
        category: "vitamin"
    },
    {
        name: "Rosehip Oil",
        rating: 1,
        benefits: "Rich in vitamins, regenerating",
        category: "oil"
    },
    {
        name: "Tea Tree Oil",
        rating: 0,
        benefits: "Antimicrobial, excellent for acne",
        category: "essential oil"
    },
    {
        name: "Witch Hazel",
        rating: 0,
        benefits: "Astringent, anti-inflammatory",
        category: "botanical"
    },
    {
        name: "Benzoyl Peroxide",
        rating: 0,
        benefits: "Kills acne bacteria, powerful acne treatment",
        category: "active"
    },
    {
        name: "Alpha Arbutin",
        rating: 0,
        benefits: "Brightening, reduces hyperpigmentation",
        category: "active"
    },
    {
        name: "Tranexamic Acid",
        rating: 0,
        benefits: "Brightens skin, reduces dark spots",
        category: "active"
    }
];

// Helper function to search ingredients
function searchIngredient(query) {
    const lowerQuery = query.toLowerCase().trim();
    return ingredientsDatabase.filter(ingredient =>
        ingredient.name.toLowerCase().includes(lowerQuery)
    );
}

// Helper function to get ingredient by exact name
function getIngredient(name) {
    const lowerName = name.toLowerCase().trim();
    return ingredientsDatabase.find(ingredient =>
        ingredient.name.toLowerCase() === lowerName
    );
}

// Helper function to get ingredients by rating
function getIngredientsByRating(rating) {
    return ingredientsDatabase.filter(ingredient =>
        ingredient.rating === rating
    );
}

// Helper function to get safe ingredients (rating 0-2)
function getSafeIngredients() {
    return ingredientsDatabase.filter(ingredient =>
        ingredient.rating <= 2
    );
}

// Helper function to get comedogenic ingredients (rating 3-5)
function getComedogenicIngredients() {
    return ingredientsDatabase.filter(ingredient =>
        ingredient.rating >= 3
    );
}
