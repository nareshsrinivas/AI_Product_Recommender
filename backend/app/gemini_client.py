import google.generativeai as genai
from .config import settings
from . import schemas
from typing import List

genai.configure(api_key=settings.GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-pro')

def get_recommendations(preference: str, products: List[schemas.Product]) -> List[int]:
    product_list_text = "\n".join([
        f"ID: {p.id}, Name: {p.name}, Price: ${p.price}, Category: {p.category}, Description: {p.description}"
        for p in products
    ])

    prompt = f"""
    You are a helpful shopping assistant.
    User Preference: "{preference}"

    Available Products:
    {product_list_text}

    Task: Recommend products from the list above that best match the user's preference.
    Return ONLY a comma-separated list of Product IDs. Do not include any other text or explanation.
    If no products match, return strictly nothing or empty string.
    Example Response: 1, 4, 10
    """

    try:
        response = model.generate_content(prompt)
        response_text = response.text.strip()
        
        if not response_text:
            return []
            
        # Parse comma-separated IDs
        product_ids = [int(id.strip()) for id in response_text.split(',') if id.strip().isdigit()]
        return product_ids
    except Exception as e:
        print(f"Error calling Gemini: {e}")
        print("Falling back to keyword matching...")
        return keyword_fallback(preference, products)

def keyword_fallback(preference: str, products: List[schemas.Product]) -> List[int]:
    """
    Simple fallback that matches words in preference to product name/category/description.
    """
    preference_words = [w.lower() for w in preference.split() if len(w) > 3] # Filter small words
    if not preference_words:
        return []

    matched_ids = set()
    for p in products:
        score = 0
        text_to_search = (p.name + " " + p.category + " " + p.description).lower()
        
        for word in preference_words:
            if word in text_to_search:
                score += 1
        
        if score > 0:
            matched_ids.add(p.id)
    
    return list(matched_ids)
