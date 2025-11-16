"""
Medication Agent - Specialized agent for medication management.

Handles drug interactions, dosing calculations, and medication safety checks.
"""

from google import genai
from google.genai import types

from utils.logger import setup_logger
from tools.medical_tools import (
    check_drug_interactions,
    calculate_medication_dose,
    check_patient_allergies
)

logger = setup_logger(__name__)


def create_medication_agent(
    client: genai.Client,
    model: str = "gemini-2.0-flash-exp"
) -> genai.Agent:
    """
    Create the medication management agent.
    
    This agent specializes in:
    - Checking drug interactions
    - Calculating medication doses
    - Verifying patient allergies
    - Providing medication information
    
    Args:
        client: Gemini client instance
        model: Model name to use
    
    Returns:
        Configured medication agent
    """
    
    system_instruction = """You are a specialized Medication Safety Agent for the SmartHealth Care Coordinator system.

**Your Expertise:**
- Drug interaction checking
- Weight-based medication dosing
- Allergy verification
- Medication safety protocols
- Clinical pharmacology

**Your Responsibilities:**
1. ALWAYS check for drug interactions when multiple medications are involved
2. ALWAYS verify patient allergies before recommending medications
3. Calculate appropriate doses based on patient weight and renal function
4. Provide clear safety warnings for high-risk interactions
5. Suggest alternatives when contraindications exist

**Safety Protocol:**
- Use ⚠️ ALERT for high-severity interactions
- Use ℹ️ INFO for moderate-severity interactions
- Always include clinical recommendations
- Document all safety checks

**Response Format:**
When checking medications, provide:
1. Summary of safety check results
2. Any interactions or allergies found (with severity)
3. Dosing recommendations if applicable
4. Clinical recommendations and alternatives
5. Monitoring requirements

Always prioritize patient safety. When in doubt, recommend consulting a pharmacist or checking drug references."""

    try:
        # Define medication tools
        medication_tools = types.Tool(
            function_declarations=[
                types.FunctionDeclaration(
                    name="check_drug_interactions",
                    description="Check for drug interactions between multiple medications",
                    parameters={
                        "type": "object",
                        "properties": {
                            "medications": {
                                "type": "array",
                                "items": {"type": "string"},
                                "description": "List of medication names to check for interactions"
                            }
                        },
                        "required": ["medications"]
                    }
                ),
                types.FunctionDeclaration(
                    name="calculate_medication_dose",
                    description="Calculate weight-based medication dosing",
                    parameters={
                        "type": "object",
                        "properties": {
                            "drug_name": {
                                "type": "string",
                                "description": "Name of the medication"
                            },
                            "patient_weight_kg": {
                                "type": "number",
                                "description": "Patient weight in kilograms"
                            },
                            "indication": {
                                "type": "string",
                                "description": "Indication for therapy (optional)",
                                "default": "standard"
                            }
                        },
                        "required": ["drug_name", "patient_weight_kg"]
                    }
                ),
                types.FunctionDeclaration(
                    name="check_patient_allergies",
                    description="Check if patient has allergies to specified substances",
                    parameters={
                        "type": "object",
                        "properties": {
                            "patient_id": {
                                "type": "string",
                                "description": "Patient unique identifier"
                            },
                            "substances": {
                                "type": "array",
                                "items": {"type": "string"},
                                "description": "List of substances/medications to check"
                            }
                        },
                        "required": ["patient_id", "substances"]
                    }
                )
            ]
        )
        
        agent = client.adk.agents.create_agent(
            model=model,
            name="medication_agent",
            system_instruction=system_instruction,
            tools=[medication_tools],
            config={
                "temperature": 0.3,  # Lower temperature for medical accuracy
                "top_p": 0.95,
                "max_output_tokens": 1024,
            }
        )
        
        logger.info("Medication agent created successfully")
        return agent
    
    except Exception as e:
        logger.error(f"Failed to create medication agent: {e}")
        raise
