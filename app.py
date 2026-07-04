import streamlit as st
import os
from google import genai
from google.genai import types

# ---------------------------------------------------------------------------
# PAGE CONFIGURATION & INITIALIZATION
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Roots & Routes | GenAI Cultural Explorer",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize Session State for Chat
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------------------------------------------------------------------
# SIDEBAR: API KEY & SETTINGS
# ---------------------------------------------------------------------------
with st.sidebar:
    st.title("🌍 Roots & Routes")
    st.caption("Powered by Google Gemini 2.5 & Streamlit")
    st.divider()
    
    # Allow user to input API Key securely
    api_key = st.text_input("Enter Google Gemini API Key:", type="password", help="Get a free key from aistudio.google.com")
    if not api_key:
        api_key = os.getenv("GEMINI_API_KEY")
        
    st.divider()
    st.markdown("### 🧭 Travel Persona")
    travel_persona = st.selectbox(
        "Select your exploration style:",
        ["The Folklorist (Myth & Storytelling)", "The Gastronome (Culinary Heritage)", "The Historian (Architecture & Archives)", "The Eco-Adventurer (Sustainable & Slow Travel)"]
    )
    
    st.divider()
    st.markdown("💡 *Tip: This platform actively redirects foot traffic from overcrowded hotspots to preserve local heritage.*")

# Stop execution if no API key is provided
if not api_key:
    st.info("👋 Welcome! Please enter your Google Gemini API Key in the sidebar to begin exploring.")
    st.stop()

# Initialize GenAI Client
try:
    client = genai.Client(api_key=api_key)
    MODEL_ID = "gemini-2.5-flash"  # Fast, highly capable model for interactive tools
except Exception as e:
    st.error(f"Failed to initialize Gemini Client: {e}")
    st.stop()

# ---------------------------------------------------------------------------
# MAIN USER INTERFACE (TABS)
# ---------------------------------------------------------------------------
st.title("🧭 Roots & Routes: Authentic Cultural Discovery")
st.write("Discover hidden heritage, avoid tourist traps, and engage meaningfully with local communities.")

tab1, tab2, tab3 = st.tabs(["🚀 Smart Overtourism Router", "🗣️ Living History Chat", "🏺 Local Artisan Finder"])

# --- TAB 1: OVERTOURISM MITIGATION ROUTER ---
with tab1:
    st.header("Dynamically Route Around Overcrowded Hotspots")
    st.write("Enter a popular (and often overcrowded) tourist attraction. Our AI will suggest culturally equivalent, authentic alternatives nearby.")
    
    col1, col2 = st.columns([1, 2])
    with col1:
        destination = st.text_input("Target City/Region:", "Kyoto, Japan")
        hotspot = st.text_input("Overcrowded Hotspot:", "Fushimi Inari Shrine")
        pace = st.select_slider("Walking Pace:", options=["Relaxed", "Moderate", "Fast"])
        route_btn = st.button("Generate Alternative Route", type="primary", use_container_width=True)
        
    with col2:
        if route_btn:
            with st.spinner("Analyzing crowd dynamics and searching cultural archives..."):
                prompt = f"""
                Act as a master sustainable travel planner and local historian ({travel_persona}).
                A traveler wants to visit '{hotspot}' in '{destination}', but we want to mitigate overtourism.
                
                Please provide:
                1. A brief explanation of why '{hotspot}' is culturally significant.
                2. TWO nearby 'Hidden Gem' alternatives within a 15-minute walk or short transit ride that share similar historical/spiritual significance without the massive crowds.
                3. A customized mini-itinerary for a {pace.lower()} pace connecting these hidden gems.
                4. One local etiquette tip for visiting these lesser-known sites respectfully.
                
                Format with clear headings and bullet points.
                """
                try:
                    response = client.models.generate_content(model=MODEL_ID, contents=prompt)
                    st.markdown(response.text)
                except Exception as e:
                    st.error(f"Error generating route: {e}")

# --- TAB 2: LIVING HISTORY CHAT ---
with tab2:
    st.header("Conversational Historical Personas")
    st.write("Converse with an AI persona grounded in regional folklore and history.")
    
    col_char1, col_char2 = st.columns(2)
    with col_char1:
        chat_location = st.text_input("Location Context:", "Athens, Greece")
    with col_char2:
        character = st.text_input("Who would you like to speak with?", "A 5th-century BCE Athenian architect building the Parthenon")
        
    if st.button("Start New Conversation"):
        st.session_state.messages = []
        system_intro = f"You are acting as {character} in {chat_location}. Stay completely in character, use historically accurate context, and share fascinating cultural anecdotes. Welcome the traveler warmly."
        st.session_state.messages.append({"role": "system", "content": system_intro})
        
    # Display Chat History
    for msg in st.session_state.messages:
        if msg["role"] != "system":
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])
                
    # Chat Input
    if user_input := st.chat_input("Ask a question about their life, craft, or era..."):
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)
            
        with st.chat_message("assistant"):
            with st.spinner("Translating across time..."):
                # Prepare conversation history for Gemini
                history_text = "\n".join([f"{m['role']}: {m['content']}" for m in st.session_state.messages])
                try:
                    response = client.models.generate_content(model=MODEL_ID, contents=history_text)
                    reply = response.text
                    st.markdown(reply)
                    st.session_state.messages.append({"role": "assistant", "content": reply})
                except Exception as e:
                    st.error(f"Chat error: {e}")

# --- TAB 3: ARTISAN WORKSHOP FINDER ---
with tab3:
    st.header("Connect with Authentic Local Artisans")
    st.write("Generate ideas for hands-on, community-based micro-experiences that directly support traditional craftsmen.")
    
    artisan_city = st.text_input("Where are you traveling?", "Oaxaca, Mexico", key="artisan_city")
    craft_type = st.selectbox("Craft / Experience Type:", ["Textiles & Weaving", "Pottery & Ceramics", "Traditional Culinary & Fermentation", "Woodworking & Carving", "Folk Music & Dance"])
    
    if st.button("Find Authentic Workshops"):
        with st.spinner("Connecting with local cultural guilds..."):
            prompt = f"""
            Identify three authentic, traditional artisan workshop concepts for '{craft_type}' in '{artisan_city}'.
            For each workshop, provide:
            - **Workshop Name & Craft Overview**: What will the traveler learn?
            - **Cultural Heritage Context**: Why is this craft vital to the identity of {artisan_city}?
            - **Community Impact**: How participating directly supports local families or preservation funds.
            - **Language & Etiquette Bridge**: 2 essential local phrases or cultural tips for a non-local attending this workshop.
            """
            try:
                response = client.models.generate_content(model=MODEL_ID, contents=prompt)
                st.markdown(response.text)
            except Exception as e:
                st.error(f"Error fetching workshops: {e}")
