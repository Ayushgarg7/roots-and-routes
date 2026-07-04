from google import genai
import streamlit as st

@st.cache_data(show_spinner=False, ttl=3600)
def generate_alternative_route(hotspot: str, destination: str, pace: str, persona: str, api_key: str) -> str:
    """Generates an alternative route. Cached for 1 hour to save API tokens on repeat queries."""
    client = genai.Client(api_key=api_key)
    prompt = f"""
    Act as a master sustainable travel planner and local historian ({persona}).
    A traveler wants to visit '{hotspot}' in '{destination}', but we want to mitigate overtourism.
    
    Please provide:
    1. A brief explanation of why '{hotspot}' is culturally significant.
    2. TWO nearby 'Hidden Gem' alternatives within a 15-minute walk or short transit ride that share similar historical/spiritual significance without the massive crowds.
    3. A customized mini-itinerary for a {pace.lower()} pace connecting these hidden gems.
    4. One local etiquette tip for visiting these lesser-known sites respectfully.
    
    Format with clear headings and bullet points.
    """
    response = client.models.generate_content(model="gemini-2.5-flash", contents=prompt)
    return response.text

@st.cache_data(show_spinner=False, ttl=3600)
def generate_artisan_workshops(craft_type: str, city: str, api_key: str) -> str:
    """Generates authentic workshop recommendations. Cached for 1 hour."""
    client = genai.Client(api_key=api_key)
    prompt = f"""
    Identify three authentic, traditional artisan workshop concepts for '{craft_type}' in '{city}'.
    For each workshop, provide:
    - **Workshop Name & Craft Overview**: What will the traveler learn?
    - **Cultural Heritage Context**: Why is this craft vital to the identity of {city}?
    - **Community Impact**: How participating directly supports local families or preservation funds.
    - **Language & Etiquette Bridge**: 2 essential local phrases or cultural tips for a non-local attending this workshop.
    """
    response = client.models.generate_content(model="gemini-2.5-flash", contents=prompt)
    return response.text

def generate_chat_reply(history: list, api_key: str) -> str:
    """Handles dynamic historical chat generation. Not cached to allow conversation flow."""
    client = genai.Client(api_key=api_key)
    # Combine history into a single prompt for robust text generation
    history_text = "\n".join([f"{m['role']}: {m['content']}" for m in history])
    response = client.models.generate_content(model="gemini-2.5-flash", contents=history_text)
    return response.text