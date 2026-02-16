import sys
import os

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "."))
sys.path.insert(0, PROJECT_ROOT)

import streamlit as st
import json
import time

# -------------------------
# Page Configuration
# -------------------------
st.set_page_config(
    page_title="AARA – Binghalib AI Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -------------------------
# Custom CSS - Dark Professional Theme
# -------------------------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    .stApp {
        background: #0f1729;
    }
    
    .main .block-container {
        max-width: 900px;
        padding: 2rem 2rem 6rem 2rem;
    }
    
    .chat-header {
        background: linear-gradient(135deg, #1e3a8a 0%, #312e81 100%);
        padding: 1.5rem 2rem;
        border-radius: 15px;
        margin: -2rem -2rem 2rem -2rem;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
    }
    
    .chat-title h1 {
        color: white;
        font-size: 1.6rem;
        font-weight: 600;
        margin: 0;
    }
    
    .stChatMessage {
        background: transparent !important;
        padding: 0 !important;
        margin-bottom: 1rem !important;
    }
    
    [data-testid="stChatMessageContent"] {
        background: #1e293b;
        border: 1px solid #334155;
        border-radius: 12px;
        padding: 1.2rem 1.5rem;
        color: #e2e8f0;
        line-height: 1.7;
    }
    
    [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) [data-testid="stChatMessageContent"] {
        background: #dc2626;
        color: white;
        border: none;
        margin-left: auto;
        max-width: 70%;
    }
    
    [data-testid="stChatMessageContent"] a {
        color: #60a5fa;
        text-decoration: none;
        border-bottom: 1px solid #60a5fa;
    }
    
    .stChatInputContainer {
        position: fixed;
        bottom: 0;
        left: 0;
        right: 0;
        background: #0f1729;
        padding: 1.5rem;
        border-top: 1px solid #334155;
        z-index: 1000;
    }
    
    [data-testid="stChatInput"] {
        background: #1e293b !important;
        border: 1px solid #334155 !important;
        border-radius: 12px !important;
        color: white !important;
    }
</style>
""", unsafe_allow_html=True)

# -------------------------
# Load Data
# -------------------------
@st.cache_data
def load_navigation_data():
    """Load the navigation JSON data"""
    try:
        with open('binghalib_data.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        st.error("⚠️ binghalib_data.json not found!")
        return None

data = load_navigation_data()

# -------------------------
# Session State
# -------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -------------------------
# Header
# -------------------------
st.markdown("""
<div class="chat-header">
    <div class="chat-title">
        <h1>🤖 AARA - Your Binghalib Assistant</h1>
    </div>
</div>
""", unsafe_allow_html=True)

# -------------------------
# Response Generator Functions
# -------------------------

def get_greeting():
    """Initial greeting from data"""
    response = f"Hi there! 👋 I'm **AARA**, your Binghalib assistant.\n\n"
    response += "I'm here to help you with **Binghalib Group** services only.\n\n"
    response += "**What would you like to explore?**\n\n"
    
    for cat in data['main_categories']:
        response += f"{cat['icon']} **{cat['name']}** - {cat['description']}\n\n"
    
    response += "\n📞 **Contact** - Get in touch with us\n"
    response += "💼 **Careers** - Join our team\n\n"
    response += "*Type the category name to get started!*"
    
    return response

def get_division_menu(division_id):
    """Show service categories for a division"""
    division_data = data['categories'].get(division_id)
    if not division_data:
        return None
    
    response = f"{division_data['aara_response']}\n\n"
    
    for service in division_data['service_categories']:
        response += f"📌 **{service['name']}**\n{service['description']}\n\n"
    
    response += "\n*Which service would you like to know more about?*"
    return response

def get_company_details(division_id, service_id):
    """Get detailed company information"""
    division_data = data['categories'].get(division_id)
    if not division_data or 'companies' not in division_data:
        return None
    
    companies = division_data['companies'].get(service_id, [])
    if not companies:
        return None
    
    response = "Great! Here's the detailed information:\n\n"
    
    for idx, company in enumerate(companies, 1):
        # Company header
        if len(companies) > 1:
            response += f"## Company {idx}: {company['company_name']}\n"
        else:
            response += f"## {company['company_name']}\n"
        
        response += f"**Branch:** {company['branch']}\n\n"
        
        # Specialization
        if 'specialization' in company:
            response += f"**Specialization:**\n{company['specialization']}\n\n"
        
        # Description
        if 'description' in company:
            response += f"**About:**\n{company['description']}\n\n"
        
        # Services
        if 'services' in company:
            response += "**Services:**\n"
            for service in company['services']:
                response += f"• {service}\n"
            response += "\n"
        
        # Products
        if 'products' in company:
            response += "**Products:**\n"
            for product in company['products']:
                response += f"• {product}\n"
            response += "\n"
        
        # Industries Served
        if 'industries_served' in company:
            response += "**Industries Served:**\n"
            for industry in company['industries_served']:
                response += f"• {industry}\n"
            response += "\n"
        
        # Authorized Brands
        if 'authorized_brands' in company:
            response += "**Authorized Brands:**\n"
            brands_list = company['authorized_brands']
            if len(brands_list) > 10:
                # If many brands, display in columns
                response += ", ".join(brands_list)
                response += "\n\n"
            else:
                for brand in brands_list:
                    response += f"• {brand}\n"
                response += "\n"
        
        # Certifications
        if 'certifications' in company:
            response += "**Certifications:**\n"
            for cert in company['certifications']:
                response += f"• {cert}\n"
            response += "\n"
        
        # Traceability
        if 'traceability' in company:
            response += "**Traceability Standards:**\n"
            for trace in company['traceability']:
                response += f"• {trace}\n"
            response += "\n"
        
        # Capabilities (for services like freight)
        if 'capabilities' in company:
            response += "**Capabilities:**\n"
            for capability in company['capabilities']:
                response += f"• {capability}\n"
            response += "\n"
        
        # Network Coverage (for freight services)
        if 'network_coverage' in company:
            response += "**Network Coverage:**\n"
            for location in company['network_coverage']:
                response += f"• {location}\n"
            response += "\n"
        
        # Contact Information
        contact = company['contact']
        response += "**📞 Contact Information:**\n\n"
        response += f"📧 **Email:** {contact['email']}\n"
        response += f"☎️ **Phone:** {contact['phone']}\n"
        
        if contact.get('website'):
            response += f"🌐 **Website:** [{contact['website']}]({contact['website']})\n"
        
        response += f"📍 **Address:** {contact['address']}\n\n"
        
        # Separator between companies
        if idx < len(companies):
            response += "---\n\n"
    
    response += "**Thank you!** 😊\n\n"
    response += "Would you like to:\n"
    response += "• Know about other services?\n"
    response += "• Contact our team?\n"
    response += "• Explore other divisions?\n\n"
    response += "*Type your choice or 'quit' to end the conversation.*"
    
    return response

def get_contact_info():
    """Get global contact information"""
    global_contact = data['global_contact']
    
    response = "**📞 Bin Ghalib Group - Contact Information**\n\n"
    
    response += "**General Inquiries:**\n"
    response += f"📧 **Email:** {global_contact['email']}\n\n"
    
    response += "**Office Locations:**\n\n"
    
    response += f"**🏢 Sharjah (Headquarters):**\n"
    response += f"📍 {global_contact['addresses']['sharjah']}\n"
    response += f"☎️ {global_contact['phone_numbers']['sharjah']}\n\n"
    
    response += f"**🏢 Dubai:**\n"
    response += f"📍 {global_contact['addresses']['dubai']}\n"
    response += f"☎️ {global_contact['phone_numbers']['dubai']}\n\n"
    
    response += f"**🏢 Abu Dhabi:**\n"
    response += f"📍 {global_contact['addresses']['abu_dhabi']}\n"
    response += f"☎️ {global_contact['phone_numbers']['abu_dhabi']}\n\n"
    
    response += f"**🏢 Doha, Qatar:**\n"
    response += f"📍 {global_contact['addresses']['doha']}\n"
    response += f"☎️ {global_contact['phone_numbers']['qatar']}\n\n"
    
    response += "**Thank you!** 😊"
    
    return response

def get_careers_info():
    """Get careers information"""
    return """**💼 Careers at Bin Ghalib Group**

We're always looking for talented individuals to join our team!

**Available Opportunities:**
• Manufacturing Positions
• Engineering Roles
• Trading & Sales
• Service Technicians
• Administrative Roles

**How to Apply:**
📧 **Email:** careers@binghalib.com
📧 **General:** info@binghalib.com
☎️ **Phone:** +971-6-513-5777

**Thank you for your interest!** 😊"""

def get_out_of_scope_response():
    """Response for non-Binghalib queries"""
    return """I apologize, but I'm **AARA**, specifically designed to assist with **Bin Ghalib Group** services only.

I can help you with:
🏭 **Manufacturing** - Switchgear, Control Valves, Windows, Doors, etc.
⚙️ **Engineering** - Electrical Contracting, BMS, Automation
🔌 **Trading** - LV Components, Instruments
🛠️ **Services** - Calibration, Freight Forwarding

📞 **Contact Information**
💼 **Career Opportunities**

*How can I help you with Binghalib services?*"""

def get_quit_message():
    """Goodbye message"""
    return """**Thank you for chatting with me!** 😊

It was great helping you learn about Bin Ghalib Group.

**Quick Contact:**
📧 info@binghalib.com
☎️ +971-6-513-5777
🌐 www.binghalib.com

Have a wonderful day! 👋"""

# -------------------------
# Smart Query Matcher
# -------------------------

def match_query(user_input):
    """Match user input to categories and services"""
    user_lower = user_input.lower()
    
    # Check for quit
    if any(word in user_lower for word in ["quit", "bye", "exit", "stop"]):
        return ("quit", None, None)
    
    # Check for contact
    if "contact" in user_lower or "reach" in user_lower or "location" in user_lower:
        return ("contact", None, None)
    
    # Check for careers
    if any(word in user_lower for word in ["career", "job", "hiring", "work"]):
        return ("careers", None, None)
    
    # Enhanced service matching with specific keywords
    service_keywords = {
        # Trading services
        ('trading', 'electrical_trading'): ['electrical trading', 'electrical components', 'lv components', 'electrical'],
        ('trading', 'instrumentation'): ['instrumentation', 'instruments', 'measurement instruments'],
        
        # Services
        ('services', 'calibration'): ['calibration', 'calibrate', 'measurement calibration'],
        ('services', 'freight_solutions'): ['freight', 'cargo', 'logistics', 'shipping', 'freight solutions'],
        
        # Manufacturing
        ('manufacturing', 'lv_switchgear'): ['switchgear', 'lv switchgear', 'low voltage switchgear'],
        ('manufacturing', 'upvc_windows_doors'): ['upvc', 'windows', 'doors', 'upvc windows', 'upvc doors'],
        ('manufacturing', 'fly_screens_blinds'): ['fly screens', 'blinds', 'screens'],
        ('manufacturing', 'control_valves'): ['control valves', 'valves', 'valve'],
        ('manufacturing', 'measuring_control_systems'): ['measuring', 'control systems', 'measuring systems'],
        ('manufacturing', 'wireless_communication'): ['wireless', 'wireless communication'],
        
        # Engineering
        ('engineering', 'industrial_automation'): ['automation', 'industrial automation', 'automated'],
        ('engineering', 'electrical_contracting'): ['electrical contracting', 'contracting', 'electrical contractor'],
        ('engineering', 'wireless_data_communication'): ['wireless data', 'data communication'],
        ('engineering', 'building_management_system'): ['bms', 'building management', 'building management system']
    }
    
    # Check for specific service matches first (more specific than category)
    for (div_id, service_id), keywords in service_keywords.items():
        for keyword in keywords:
            if keyword in user_lower:
                return ("service", div_id, service_id)
    
    # Check main categories (only if no service match)
    for category in data['main_categories']:
        if category['name'].lower() in user_lower or category['id'] in user_lower:
            return ("division", category['id'], None)
    
    # Check service categories within divisions (fallback)
    for div_id, div_data in data['categories'].items():
        for service in div_data['service_categories']:
            # Check by service ID
            if service['id'] in user_lower:
                return ("service", div_id, service['id'])
    
    # Check if it's a Binghalib-related query
    binghalib_keywords = ["binghalib", "bin ghalib", "vbg", "tamco", "rolli", "alphatech", 
                         "time cargo", "btech", "mem", "intech", "marshall"]
    
    if any(keyword in user_lower for keyword in binghalib_keywords):
        return ("greeting", None, None)  # Show main menu
    
    # Out of scope
    return ("out_of_scope", None, None)

# -------------------------
# Chat Handler
# -------------------------

# Display welcome message
if len(st.session_state.messages) == 0:
    greeting = get_greeting()
    st.session_state.messages.append({"role": "assistant", "content": greeting})

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
user_input = st.chat_input("Type your message...")

if user_input:
    # Add user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)
    
    # Process and respond
    with st.chat_message("assistant"):
        query_type, param1, param2 = match_query(user_input)
        
        if query_type == "quit":
            response = get_quit_message()
        
        elif query_type == "contact":
            response = get_contact_info()
        
        elif query_type == "careers":
            response = get_careers_info()
        
        elif query_type == "division":
            response = get_division_menu(param1)
            if not response:
                response = get_greeting()
        
        elif query_type == "service":
            response = get_company_details(param1, param2)
            if not response:
                response = get_division_menu(param1) or get_greeting()
        
        elif query_type == "greeting":
            response = get_greeting()
        
        else:  # out_of_scope
            response = get_out_of_scope_response()
        
        st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})