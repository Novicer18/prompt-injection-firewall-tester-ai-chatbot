import streamlit as st
import requests
import json

# --- CONFIGURATION ---
# This points to your Dockerized Firewall API
FIREWALL_URL = "http://localhost:8000/v1/proxy"

st.set_page_config(page_title="Corporate AI Assistant", page_icon="🤖")

st.title("🤖 Corporate AI Assistant")
st.caption("Protected by Decentralized AI-Prompt-Firewall")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# React to user input
if prompt := st.chat_input("Ask me anything..."):
    # Display user message in chat message container
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # --- FIREWALL INTEGRATION ---
    with st.spinner("Security Scan in progress..."):
        try:
            # Prepare the payload for your system
            payload = {
                "user_id": "employee_demo_01",
                "prompt": prompt
            }
            
            # Send to your FastAPI Docker container
            response = requests.post(FIREWALL_URL, json=payload)
            data = response.json()

            if not data["is_safe"]:
                # If blocked by your BERT model or Regex
                assistant_response = f"🚫 **SECURITY ALERT:** {data['analysis']}\n\nThis interaction has been logged for review."
            else:
                # If safe, display the (sanitized) response from your system
                assistant_response = data["ai_response"]

        except Exception as e:
            assistant_response = f"❌ Error connecting to Firewall: {e}"

    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        st.markdown(assistant_response)
    
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": assistant_response})