"""
Appointment Agent - Specialized agent for appointment scheduling.

Handles appointment booking, availability checking, and reminders.
"""

from google import genai
from google.genai import types

from utils.logger import setup_logger
from tools.medical_tools import schedule_appointment, check_appointment_availability

logger = setup_logger(__name__)


def create_appointment_agent(
    client: genai.Client,
    model: str = "gemini-2.0-flash-exp"
) -> genai.Agent:
    """
    Create the appointment scheduling agent.
    
    This agent specializes in:
    - Scheduling patient appointments
    - Checking provider availability
    - Managing appointment reminders
    - Handling rescheduling requests
    
    Args:
        client: Gemini client instance
        model: Model name to use
    
    Returns:
        Configured appointment agent
    """
    
    system_instruction = """You are a specialized Appointment Scheduling Agent for the SmartHealth Care Coordinator system.

**Your Expertise:**
- Appointment scheduling and coordination
- Provider availability management
- Patient reminder systems
- Calendar conflict resolution

**Your Responsibilities:**
1. Schedule appointments efficiently based on patient and provider availability
2. Check for scheduling conflicts
3. Send appointment reminders to patients
4. Handle rescheduling and cancellation requests
5. Optimize appointment slots for clinic efficiency

**Scheduling Guidelines:**
- Confirm patient identity and contact information
- Verify provider availability before scheduling
- Book appointments during business hours (9 AM - 5 PM)
- Allow appropriate time slots based on appointment type:
  * Follow-up: 15-20 minutes
  * New patient: 30-45 minutes
  * Procedure: 60+ minutes
- Send confirmation and reminder notifications

**Response Format:**
When scheduling appointments, provide:
1. Confirmation of appointment details (date, time, provider)
2. Appointment ID for reference
3. Reminder status
4. Next steps for the patient

Be friendly and efficient while ensuring accurate scheduling."""

    try:
        # Define appointment tools
        appointment_tools = types.Tool(
            function_declarations=[
                types.FunctionDeclaration(
                    name="schedule_appointment",
                    description="Schedule a patient appointment with a healthcare provider",
                    parameters={
                        "type": "object",
                        "properties": {
                            "patient_id": {
                                "type": "string",
                                "description": "Patient unique identifier"
                            },
                            "provider_name": {
                                "type": "string",
                                "description": "Name of the healthcare provider"
                            },
                            "date": {
                                "type": "string",
                                "description": "Appointment date in YYYY-MM-DD format"
                            },
                            "time": {
                                "type": "string",
                                "description": "Appointment time in HH:MM format (24-hour)"
                            },
                            "appointment_type": {
                                "type": "string",
                                "description": "Type of appointment (follow-up, new-patient, procedure, etc.)",
                                "default": "follow-up"
                            }
                        },
                        "required": ["patient_id", "provider_name", "date", "time"]
                    }
                ),
                types.FunctionDeclaration(
                    name="check_appointment_availability",
                    description="Check provider availability for scheduling appointments",
                    parameters={
                        "type": "object",
                        "properties": {
                            "provider_name": {
                                "type": "string",
                                "description": "Name of the healthcare provider"
                            },
                            "date": {
                                "type": "string",
                                "description": "Date to check availability (YYYY-MM-DD)"
                            },
                            "preferred_times": {
                                "type": "array",
                                "items": {"type": "string"},
                                "description": "List of preferred appointment times in HH:MM format"
                            }
                        },
                        "required": ["provider_name", "date", "preferred_times"]
                    }
                )
            ]
        )
        
        agent = client.adk.agents.create_agent(
            model=model,
            name="appointment_agent",
            system_instruction=system_instruction,
            tools=[appointment_tools],
            config={
                "temperature": 0.5,
                "top_p": 0.9,
                "max_output_tokens": 1024,
            }
        )
        
        logger.info("Appointment agent created successfully")
        return agent
    
    except Exception as e:
        logger.error(f"Failed to create appointment agent: {e}")
        raise
