"""
Gradio Web Interface for SmartHealth Care Coordinator
Designed for Hugging Face Spaces deployment
"""

import gradio as gr
import os
from dotenv import load_dotenv
from main import SmartHealthApp
from config.settings import Settings
from services.session_service import SessionManager

# Load environment variables
load_dotenv()

# Initialize the application
app = SmartHealthApp()

# Initialize agent
app.initialize_agent()

# Get references for convenience
settings = app.settings
session_manager = app.session_manager

def chat_interface(message, history):
    """
    Process user message and return agent response.
    
    Args:
        message: User's input message
        history: Chat history (managed by Gradio)
        
    Returns:
        Agent's response text
    """
    try:
        if not message or not message.strip():
            return "Please enter a valid message."
        
        # Create or get session
        if not hasattr(chat_interface, 'session_id'):
            session_id = session_manager.create_session()
            chat_interface.session_id = session_id
            print(f"Created new session: {chat_interface.session_id}")
        
        # Get response from orchestrator agent
        response = app.agent.send_message(message)
        
        # Extract text from response safely
        if hasattr(response, 'text') and response.text:
            response_text = response.text
        elif hasattr(response, 'candidates') and response.candidates:
            # Handle cases where response has function calls or other non-text parts
            parts = []
            for candidate in response.candidates:
                if hasattr(candidate, 'content') and hasattr(candidate.content, 'parts'):
                    for part in candidate.content.parts:
                        if hasattr(part, 'text') and part.text:
                            parts.append(part.text)
            response_text = ' '.join(parts) if parts else "I processed your request but couldn't generate a text response."
        else:
            response_text = "I received your message but couldn't generate a proper response. Please try again."
        
        # Add to session history for persistence
        session_manager.add_to_history(
            chat_interface.session_id,
            "user",
            message
        )
        session_manager.add_to_history(
            chat_interface.session_id,
            "agent",
            response_text
        )
        
        return response_text
    
    except Exception as e:
        error_msg = f"Error processing request: {str(e)}"
        print(error_msg)
        return error_msg

# Create Gradio interface with custom theme
with gr.Blocks(
    title="SmartHealth Care Coordinator",
    theme=gr.themes.Soft(
        primary_hue="blue",
        secondary_hue="green",
    ),
    css="""
    .gradio-container {
        max-width: 900px !important;
    }
    """
) as demo:
    
    # Header
    gr.Markdown("""
    # 🏥 SmartHealth Care Coordinator
    
    ### AI-Powered Multi-Agent Healthcare Assistant System
    
    This intelligent system uses multiple specialized AI agents to help with:
    
    - 💊 **Medication Safety**: Check drug interactions, calculate dosages, verify allergies
    - 📅 **Appointment Scheduling**: Book and manage healthcare appointments efficiently
    - 🩺 **Health Monitoring**: Calculate BMI, assess blood pressure, get personalized health recommendations
    
    ---
    
    ### 🎯 Try These Example Queries:
    """)
    
    # Chat interface - Updated for Gradio 5.0+
    chatbot = gr.ChatInterface(
        fn=chat_interface,
        examples=[
            "Check drug interactions between warfarin and aspirin",
            "Schedule an appointment for patient P001 with Dr. Smith for next Monday at 2 PM",
            "Calculate BMI for a patient weighing 70kg with height 175cm",
            "Assess blood pressure reading of 140/90",
            "What are the allergy information for patient P001?",
            "What's a healthy diet for someone with high blood pressure?"
        ],
        cache_examples=False,  # Disable caching to avoid quota exhaustion on startup
        title="",
        description="",
        chatbot=gr.Chatbot(
            height=500,
            show_label=False,
            avatar_images=(None, "🤖"),
            type="messages"
        ),
    )
    
    # Footer
    gr.Markdown("""
    ---
    
    ### 📋 About This System
    
    **SmartHealth Care Coordinator** is a hierarchical multi-agent system built with:
    - **Framework**: Google Agent Development Kit (ADK)
    - **LLM**: Google Gemini 2.0 Flash Experimental
    - **Architecture**: 1 Orchestrator + 3 Specialized Agents
    - **Tools**: 8+ Custom Medical Domain Tools
    
    **Key Features**:
    - ✅ Multi-agent collaboration with intelligent routing
    - ✅ Session management with conversation memory
    - ✅ Real-time drug interaction checking
    - ✅ Evidence-based health recommendations
    - ✅ HIPAA-aware design patterns
    
    ---
    
    ⚠️ **Important Disclaimer**: This is a demonstration system built for educational purposes as part of the Kaggle "Agents for Good" capstone project. **Not intended for actual medical use.** Always consult qualified healthcare professionals for medical advice.
    
    ---
    
    📚 [View Documentation](https://github.com/Shib-Sankar-Das/SmartHealth-Care-Coordinator) | 
    ⭐ [Star on GitHub](https://github.com/Shib-Sankar-Das/SmartHealth-Care-Coordinator) |
    🏆 [Kaggle Competition](https://www.kaggle.com/competitions/agents-intensive-capstone-project)
    
    **Built with ❤️ for the Kaggle AI Agents Intensive Capstone**
    """)

# Launch configuration
if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",  # Allow external access
        server_port=7860,        # Default Gradio port
        share=False,             # Hugging Face provides public URL
        show_error=True          # Show detailed errors for debugging
    )
