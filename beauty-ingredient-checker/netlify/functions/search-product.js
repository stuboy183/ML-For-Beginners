// Netlify Serverless Function for AI Product Search
// This function acts as a backend proxy to avoid CORS issues

const fetch = require('node-fetch');

exports.handler = async (event, context) => {
    // Only allow POST requests
    if (event.httpMethod !== 'POST') {
        return {
            statusCode: 405,
            body: JSON.stringify({ error: 'Method not allowed' })
        };
    }

    try {
        const { productName, provider, apiKey } = JSON.parse(event.body);

        // Validate input
        if (!productName || !provider || !apiKey) {
            return {
                statusCode: 400,
                body: JSON.stringify({ error: 'Missing required parameters: productName, provider, or apiKey' })
            };
        }

        let ingredients = [];

        // Route to appropriate AI provider
        switch (provider) {
            case 'openai':
                ingredients = await searchWithOpenAI(productName, apiKey);
                break;
            case 'anthropic':
                ingredients = await searchWithAnthropic(productName, apiKey);
                break;
            case 'groq':
                ingredients = await searchWithGroq(productName, apiKey);
                break;
            default:
                return {
                    statusCode: 400,
                    body: JSON.stringify({ error: 'Invalid provider. Use: openai, anthropic, or groq' })
                };
        }

        return {
            statusCode: 200,
            headers: {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Headers': 'Content-Type'
            },
            body: JSON.stringify({ ingredients })
        };

    } catch (error) {
        console.error('Error:', error);
        return {
            statusCode: 500,
            headers: {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            body: JSON.stringify({
                error: error.message || 'Internal server error',
                details: error.toString()
            })
        };
    }
};

// OpenAI GPT-4 Integration
async function searchWithOpenAI(productName, apiKey) {
    const response = await fetch('https://api.openai.com/v1/chat/completions', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${apiKey}`
        },
        body: JSON.stringify({
            model: 'gpt-4',
            messages: [
                {
                    role: 'system',
                    content: 'You are a beauty product expert. When given a product name, search your knowledge for that product and return ONLY the complete ingredient list as a JSON object with this exact format: {"ingredients": ["ingredient1", "ingredient2", ...]}. Use the most common/popular version of the product if multiple variants exist. If you cannot find the product, return {"ingredients": []}. Do not include any other text or explanation.'
                },
                {
                    role: 'user',
                    content: `Find the complete ingredient list for this beauty product: ${productName}`
                }
            ],
            temperature: 0.3,
            max_tokens: 1000
        })
    });

    if (!response.ok) {
        const errorData = await response.text();
        throw new Error(`OpenAI API error: ${response.status} - ${errorData}`);
    }

    const data = await response.json();
    const content = data.choices[0].message.content;

    // Parse the JSON response
    const parsed = JSON.parse(content);
    return parsed.ingredients || [];
}

// Anthropic Claude Integration
async function searchWithAnthropic(productName, apiKey) {
    const response = await fetch('https://api.anthropic.com/v1/messages', {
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
                    content: `You are a beauty product expert. Find the complete ingredient list for this product: "${productName}".

Return ONLY a JSON object with this exact format:
{"ingredients": ["ingredient1", "ingredient2", ...]}

Use the most common version of the product if multiple variants exist. If you cannot find the product, return {"ingredients": []}.

Do not include any other text, explanations, or markdown formatting. Just the raw JSON object.`
                }
            ]
        })
    });

    if (!response.ok) {
        const errorData = await response.text();
        throw new Error(`Anthropic API error: ${response.status} - ${errorData}`);
    }

    const data = await response.json();
    const content = data.content[0].text;

    // Parse the JSON response
    const parsed = JSON.parse(content);
    return parsed.ingredients || [];
}

// Groq (Llama) Integration
async function searchWithGroq(productName, apiKey) {
    const response = await fetch('https://api.groq.com/openai/v1/chat/completions', {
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
            temperature: 0.3,
            max_tokens: 1000
        })
    });

    if (!response.ok) {
        const errorData = await response.text();
        throw new Error(`Groq API error: ${response.status} - ${errorData}`);
    }

    const data = await response.json();
    const content = data.choices[0].message.content;

    // Parse the JSON response
    const parsed = JSON.parse(content);
    return parsed.ingredients || [];
}
