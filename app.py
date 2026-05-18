import streamlit as st
import requests

# Page Configuration
st.set_page_config(
    page_title="TEH YUAN HUI INTERVIEW",
    layout="wide",
)

# Custom CSS for aesthetics
st.markdown("""
    <style>
    .stChatMessage {
        border-radius: 15px;
        margin-bottom: 10px;
    }
    .postman-container {
        position: sticky;
        top: 2rem;
        background-color: #1e1e1e;
        color: #d4d4d4;
        padding: 15px;
        border-radius: 10px;
        font-family: 'Courier New', Courier, monospace;
        max-height: 80vh;
        overflow-y: auto;
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize Session State for Chat History and Latest Response
if "messages" not in st.session_state:
    st.session_state.messages = []
if "latest_response" not in st.session_state:
    st.session_state.latest_response = None
if "show_postman" not in st.session_state:
    st.session_state.show_postman = False

def call_api(user_input):
    url = "http://localhost:4000/chat"
    payload = {
        "query": user_input,
        "user_key": "test_user_1245",
        "tenant_id": 4
    }
    
    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        postman_response = response.json()
        
        # Based on your screenshot, the field is 'answer'
        chat_response = postman_response.get("answer", "No 'answer' field found in response.")
        
        return chat_response, postman_response
    except Exception as e:
        error_msg = f"Error calling API: {str(e)}"
        return error_msg, {"error": error_msg}

# UI Layout
st.title("TEH YUAN HUI INTERVIEW")
st.markdown("---")

button_label = "Hide Latest Postman Message" if st.session_state.show_postman else "Show Latest Postman Message"
if st.button(button_label):
    st.session_state.show_postman = not st.session_state.show_postman
    st.rerun()

if st.session_state.show_postman:
    st.subheader("🚀 Latest Postman Message")
    if st.session_state.latest_response:
        st.json(st.session_state.latest_response)
    else:
        st.info("No API response yet. Send a message to see the raw data here.")
    st.markdown("---")

st.subheader("💬 Conversation")

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Enter your message here..."):
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Call API
    with st.spinner("AI is thinking..."):
        ai_reply, raw_json = call_api(prompt)
    
    # Save results
    st.session_state.messages.append({"role": "assistant", "content": ai_reply})
    st.session_state.latest_response = raw_json
    
    # Display assistant response
    with st.chat_message("assistant"):
        st.markdown(ai_reply)
    
    # Trigger rerun so the latest Postman message is ready for viewing
    st.rerun()

# Sidebar info
st.sidebar.title("Configuration")
st.sidebar.info("This application tracks your conversation history and shows the raw JSON from the latest API call.")
if st.sidebar.button("Clear Conversation"):
    st.session_state.messages = []
    st.session_state.latest_response = None
    st.session_state.show_postman = False
    st.rerun()
