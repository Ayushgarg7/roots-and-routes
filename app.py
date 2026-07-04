import streamlit as st
import os
import logging
from dotenv import load_dotenv

# Import our business logic from the new logic.py file
from logic import generate_alternative_route, generate_artisan_workshops, generate_chat_reply

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# PAGE CONFIGURATION & UI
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

# --- SIDEBAR ---
with st.sidebar:
    st.title("🌍 Roots & Routes")
    st.caption("Powered by Google Gemini 2.5 & Streamlit")
    st.divider()
    
    # Secure API Key input
    api_key_input = st.text_input(
        "Enter Google Gemini API Key:", 
        type="password", 
        help="Your API key is required to connect to Google's GenAI models. Get a free key from aistudio.google.com"
    )
    
    # Fallback to environment variable if input is empty
    api_key = api_key_input if api_key_input else os.getenv("GEMINI_API_KEY")
        
    st.divider()
    st.markdown("### 🧭 Travel Persona")
    travel_persona = st.selectbox(
        "Select your exploration style:",
        ["The Folklorist (Myth & Storytelling)", "The Gastronome (Culinary Heritage)", "The Historian (Architecture & Archives)", "The Eco-Adventurer (Sustainable & Slow Travel)"],
        help="This persona will tailor the language and focus of the AI's recommendations."
    )
    
    st.divider()
    st.info("💡 **Tip:** This platform actively redirects foot traffic from overcrowded hotspots to preserve local heritage.")

if not api_key:
    st.warning("👋 Welcome! Please enter your Google Gemini API Key in the sidebar to begin exploring.")
    st.stop() 

# --- MAIN DASHBOARD ---
st.title("🧭 Roots & Routes: Authentic Cultural Discovery")
st.markdown("Discover hidden heritage, avoid tourist traps, and engage meaningfully with local communities.")

tab1, tab2, tab3 = st.tabs(["🚀 Smart Overtourism Router", "🗣️ Living History Chat", "🏺 Local Artisan Finder"])

# --- TAB 1: OVERTOURISM MITIGATION ROUTER ---
with tab1:
    st.header("Route Around Overcrowded Hotspots")
    st.write("Find culturally equivalent, authentic alternatives to popular tourist traps.")
    
    col1, col2 = st.columns([1, 2])
    with col1:
        destination = st.text_input("Target City/Region:", "Kyoto, Japan", help="Enter the broader city or region you are visiting.")
        hotspot = st.text_input("Overcrowded Hotspot:", "Fushimi Inari Shrine", help="Enter the popular attraction you wish to avoid.")
        pace = st.select_slider("Walking Pace:", options=["Relaxed", "Moderate", "Fast"], help="Select how aggressively you want to explore the alternatives.")
        route_btn = st.button("Generate Alternative Route", type="primary", use_container_width=True)
        
    with col2:
        if route_btn:
            with st.status("Analyzing crowd dynamics and searching cultural archives...", expanded=True):
                try:
                    result = generate_alternative_route(hotspot, destination, pace, travel_persona, api_key)
                    st.markdown(result)
                except Exception as e:
                    logger.error(f"Routing Error: {e}")
                    st.error("We encountered an issue connecting to the cultural archives. Please check your API key and try again.")

# --- TAB 2: LIVING HISTORY CHAT ---
with tab2:
    st.header("Conversational Historical Personas")
    st.write("Converse directly with an AI persona grounded in regional folklore and history.")
    
    col_char1, col_char2, col_char3 = st.columns([2, 3, 1])
    with col_char1:
        chat_location = st.text_input("Location Context:", "Athens, Greece", help="Where is this conversation taking place?")
    with col_char2:
        character = st.text_input("Who are you speaking with?", "A 5th-century BCE architect", help="Describe the historical figure or everyday person you want to meet.")
    with col_char3:
        st.write("")
        st.write("")
        if st.button("Reset Chat", use_container_width=True):
            st.session_state.messages = []
            system_intro = f"You are acting as {character} in {chat_location}. Stay completely in character, use historically accurate context, and share fascinating cultural anecdotes. Welcome the traveler warmly in 1-2 sentences."
            st.session_state.messages.append({"role": "system", "content": system_intro})
            st.rerun()
            
    # Initialize first message if empty
    if not st.session_state.messages:
        system_intro = f"You are acting as {character} in {chat_location}. Stay completely in character, use historically accurate context, and share fascinating cultural anecdotes. Welcome the traveler warmly in 1-2 sentences."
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
                try:
                    reply = generate_chat_reply(st.session_state.messages, api_key)
                    st.markdown(reply)
                    st.session_state.messages.append({"role": "assistant", "content": reply})
                except Exception as e:
                    logger.error(f"Chat Error: {e}")
                    st.error("The historical connection was lost. Please verify your API key and try again.")

# --- TAB 3: ARTISAN WORKSHOP FINDER ---
with tab3:
    st.header("Connect with Authentic Local Artisans")
    st.write("Discover hands-on, community-based micro-experiences that directly support traditional craftsmen.")
    
    col_art1, col_art2 = st.columns(2)
    with col_art1:
        artisan_city = st.text_input("Where are you traveling?", "Oaxaca, Mexico", key="artisan_city", help="Enter the city to search for workshops.")
    with col_art2:
        craft_type = st.selectbox("Craft / Experience Type:", ["Textiles & Weaving", "Pottery & Ceramics", "Traditional Culinary & Fermentation", "Woodworking & Carving", "Folk Music & Dance"], help="Select the type of cultural craft you are interested in.")
    
    if st.button("Find Authentic Workshops", type="primary"):
        with st.spinner("Connecting with local cultural guilds..."):
            try:
                result = generate_artisan_workshops(craft_type, artisan_city, api_key)
                st.markdown(result)
            except Exception as e:
                logger.error(f"Workshop Error: {e}")
                st.error("Unable to retrieve workshops at this moment. Please verify your API key.")