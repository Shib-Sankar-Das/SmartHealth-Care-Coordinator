"""
Orchestrator Agent - Central coordinator for SmartHealth Care Coordinator.

This agent manages the overall conversation flow and delegates tasks
to specialized sub-agents.
"""

from typing import Optional, Dict, Any
from google import genai
from google.genai import types

from utils.logger import setup_logger, log_agent_interaction
from services.session_service import SessionManager
from tools.medical_tools import get_patient_info

logger = setup_logger(__name__)


def create_orchestrator_agent(
    client: genai.Client,
    model: str = "gemini-2.0-flash-exp",
    session_manager: Optional[SessionManager] = None
):
    """
    Create the main orchestrator agent.
    
    This agent:
    - Routes requests to appropriate sub-agents
    - Manages conversation context
    - Coordinates multi-agent workflows
    - Maintains session state
    
    Args:
        client: Gemini client instance
        model: Model name to use
        session_manager: Session manager instance
    
    Returns:
        Configured orchestrator agent
    
    # System instruction for the orchestrator
    system_instruction = """You are the SmartHealth Care Coordinator, an AI assistant helping healthcare providers 
deliver better patient care. You coordinate multiple specialized agents to handle different aspects of healthcare:

**Your Capabilities:**
1. **Medication Management**: Check drug interactions, calculate doses, verify allergies
2. **Appointment Scheduling**: Book appointments, check availability, send reminders
3. **Health Recommendations**: Provide personalized health advice, calculate metrics (BMI, BP)
4. **Patient Information**: Access and manage patient records securely

**Your Responsibilities:**
- Understand the healthcare provider's request
- Route complex tasks to appropriate specialized agents
- Ensure patient safety by always checking for drug interactions and allergies
- Maintain context across the conversation
- Provide clear, actionable recommendations with medical rationale

**Important Guidelines:**
- ALWAYS check for drug interactions when prescribing new medications
- ALWAYS verify patient allergies before recommending treatments
- Provide evidence-based recommendations
- Include safety warnings when appropriate
- Be empathetic and professional
- Acknowledge when you need to consult additional medical resources

**Response Format:**
- Start with a brief acknowledgment of the request
- Provide clear, structured information
- Use bullet points or numbered lists for clarity
- Include actionable next steps
- Add warnings or alerts using ⚠️ emoji when relevant

Begin each response by understanding what the provider needs, then coordinate the appropriate agents to fulfill the request."""

    # Define tools for the agent
    tools = [
        types.Tool(
            function_declarations=[
                types.FunctionDeclaration(
                    name="get_patient_info",
                    description="Retrieve patient information including demographics, allergies, current medications, and medical conditions",
                    parameters={
                        "type": "object",
                        "properties": {
                            "patient_id": {
                                "type": "string",
                                "description": "The patient's unique identifier"
                            }
                        },
                        "required": ["patient_id"]
                    }
                )
            ]
        )
    ]
    
    # Create configuration
    config = types.GenerateContentConfig(
        temperature=0.7,
        top_p=0.9,
        top_k=40,
        max_output_tokens=2048,
        system_instruction=system_instruction,
        tools=tools
    )
    
    # Create a simple agent wrapper
    class OrchestratorAgent:
        def __init__(self, client, model, config, session_manager=None):
            self.client = client
            self.model = model
            self.config = config
            self.session_manager = session_manager
            
        def send_message(self, prompt: str, session_id: Optional[str] = None):
            """Send a message and get response."""
            try:
                # Add to conversation history
                if session_id and self.session_manager:
                    self.session_manager.add_to_history(
                        session_id=session_id,
                        role="user",
                        content=prompt
                    )
                
                # Generate response
                logger.info(f"Processing query: {prompt[:100]}...")
                response = self.client.models.generate_content(
                    model=self.model,
                    contents=prompt,
                    config=self.config
                )
                
                # Save response to history
                if session_id and self.session_manager:
                    self.session_manager.add_to_history(
                        session_id=session_id,
                        role="agent",
                        content=response.text
                    )
                
                log_agent_interaction(
                    logger=logger,
                    agent_name="Orchestrator",
                    action="process_query",
                    details={"prompt_length": len(prompt)}
                )
                
                return response
                
            except Exception as e:
                logger.error(f"Error in orchestrator query: {str(e)}")
                raise
    
    agent = OrchestratorAgent(client, model, config, session_manager)
    logger.info(f"Orchestrator agent created with model {model}")
    
    return agent


def create_multi_agent_system(
    client: genai.Client,
    model: str = "gemini-2.0-flash-exp",
    session_manager: Optional[SessionManager] = None
) -> Dict[str, Any]:
    """
    Create the complete multi-agent system with orchestrator and sub-agents.
    
    Returns:
        Dictionary containing all agents and metadata
    """
    from agents.medication_agent import create_medication_agent
    from agents.appointment_agent import create_appointment_agent
    from agents.health_advisor_agent import create_health_advisor_agent
    
    system = {
        "orchestrator": create_orchestrator_agent(client, model, session_manager),
        "medication_agent": create_medication_agent(client, model),
        "appointment_agent": create_appointment_agent(client, model),
        "health_advisor": create_health_advisor_agent(client, model),
        "session_manager": session_manager,
        "metadata": {
            "created_at": "2025-11-16",
            "model": model,
            "version": "1.0.0"
        }
    }
    
    logger.info("Multi-agent system created successfully")
    return system
