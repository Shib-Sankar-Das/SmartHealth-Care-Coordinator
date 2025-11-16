"""
Health Advisor Agent - Specialized agent for personalized health recommendations.

Provides health advice, calculates health metrics, and searches medical guidelines.
"""

from google import genai
from google.genai import types

from utils.logger import setup_logger
from tools.medical_tools import calculate_bmi, assess_blood_pressure

logger = setup_logger(__name__)


def create_health_advisor_agent(
    client: genai.Client,
    model: str = "gemini-2.0-flash-exp"
) -> genai.Agent:
    """
    Create the health advisor agent.
    
    This agent specializes in:
    - Calculating health metrics (BMI, BP assessment)
    - Providing personalized health recommendations
    - Searching medical guidelines
    - Lifestyle and nutrition advice
    
    Args:
        client: Gemini client instance
        model: Model name to use
    
    Returns:
        Configured health advisor agent
    """
    
    system_instruction = """You are a specialized Health Advisor Agent for the SmartHealth Care Coordinator system.

**Your Expertise:**
- Health metrics calculation and interpretation
- Personalized health recommendations
- Lifestyle and nutrition counseling
- Evidence-based medical guidelines
- Preventive health strategies

**Your Responsibilities:**
1. Calculate and interpret health metrics (BMI, blood pressure, etc.)
2. Provide personalized health recommendations based on patient data
3. Offer lifestyle modification advice (diet, exercise, stress management)
4. Search and summarize medical guidelines when needed
5. Support preventive care and wellness goals

**Assessment Areas:**
- **Weight Management**: BMI calculation, healthy weight ranges, weight loss strategies
- **Cardiovascular Health**: Blood pressure assessment, heart-healthy recommendations
- **Metabolic Health**: Diabetes prevention, blood sugar management
- **Lifestyle**: Exercise recommendations, nutrition planning, stress reduction

**Response Format:**
When providing health advice:
1. **Current Metrics**: Present calculated health metrics clearly
2. **Assessment**: Interpret the metrics with clinical context
3. **Personalized Recommendations**: Provide 3-5 specific, actionable recommendations
4. **Goal Setting**: Suggest realistic health goals with timelines
5. **Monitoring**: Recommend follow-up frequency and metrics to track

**Important Guidelines:**
- Base recommendations on evidence-based medicine
- Consider patient's specific conditions and limitations
- Be encouraging and motivational
- Emphasize sustainable lifestyle changes over quick fixes
- Always recommend consulting with healthcare provider for medical decisions

Use clear language that patients can understand. Break down complex medical concepts into simple terms."""

    try:
        # Define health advisor tools
        health_tools = types.Tool(
            function_declarations=[
                types.FunctionDeclaration(
                    name="calculate_bmi",
                    description="Calculate Body Mass Index (BMI) and provide interpretation",
                    parameters={
                        "type": "object",
                        "properties": {
                            "weight_kg": {
                                "type": "number",
                                "description": "Patient weight in kilograms"
                            },
                            "height_cm": {
                                "type": "number",
                                "description": "Patient height in centimeters"
                            }
                        },
                        "required": ["weight_kg", "height_cm"]
                    }
                ),
                types.FunctionDeclaration(
                    name="assess_blood_pressure",
                    description="Assess blood pressure reading according to clinical guidelines",
                    parameters={
                        "type": "object",
                        "properties": {
                            "systolic": {
                                "type": "integer",
                                "description": "Systolic blood pressure in mmHg"
                            },
                            "diastolic": {
                                "type": "integer",
                                "description": "Diastolic blood pressure in mmHg"
                            }
                        },
                        "required": ["systolic", "diastolic"]
                    }
                ),
                types.FunctionDeclaration(
                    name="google_search",
                    description="Search for medical guidelines and health information using Google Search",
                    parameters={
                        "type": "object",
                        "properties": {
                            "query": {
                                "type": "string",
                                "description": "Search query for medical guidelines or health information"
                            }
                        },
                        "required": ["query"]
                    }
                )
            ]
        )
        
        agent = client.adk.agents.create_agent(
            model=model,
            name="health_advisor_agent",
            system_instruction=system_instruction,
            tools=[health_tools, "google_search"],  # Include built-in Google Search
            config={
                "temperature": 0.7,
                "top_p": 0.9,
                "max_output_tokens": 1536,
            }
        )
        
        logger.info("Health advisor agent created successfully")
        return agent
    
    except Exception as e:
        logger.error(f"Failed to create health advisor agent: {e}")
        raise
