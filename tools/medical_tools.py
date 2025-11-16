"""
Custom tools for SmartHealth Care Coordinator agents.

This module contains custom tool implementations for:
- Drug interaction checking
- Medication dosing calculations
- Patient database operations
- Health metrics calculations
"""

from typing import Dict, List, Optional, Any
from datetime import datetime, timedelta
import json

from utils.logger import setup_logger

logger = setup_logger(__name__)


# ============================================================================
# Drug Database and Interaction Checker
# ============================================================================

class DrugDatabase:
    """Simulated drug database with interaction data."""
    
    # Sample drug interaction database
    DRUG_INTERACTIONS = {
        ("warfarin", "aspirin"): {
            "severity": "high",
            "description": "Increased bleeding risk. Monitor INR closely.",
            "recommendation": "Consider alternative anticoagulant or antiplatelet agent."
        },
        ("warfarin", "ibuprofen"): {
            "severity": "high",
            "description": "Increased bleeding risk due to NSAID interaction.",
            "recommendation": "Use acetaminophen instead if possible."
        },
        ("lisinopril", "potassium"): {
            "severity": "moderate",
            "description": "Risk of hyperkalemia.",
            "recommendation": "Monitor serum potassium levels regularly."
        },
        ("metformin", "contrast dye"): {
            "severity": "high",
            "description": "Risk of lactic acidosis with iodinated contrast.",
            "recommendation": "Hold metformin 48 hours before and after contrast administration."
        },
        ("simvastatin", "grapefruit"): {
            "severity": "moderate",
            "description": "Grapefruit increases statin levels, risk of rhabdomyolysis.",
            "recommendation": "Avoid grapefruit juice. Consider atorvastatin if needed."
        }
    }
    
    DRUG_INFO = {
        "warfarin": {
            "class": "Anticoagulant",
            "typical_dose": "2-10 mg daily",
            "monitoring": "INR monitoring required"
        },
        "aspirin": {
            "class": "Antiplatelet",
            "typical_dose": "81-325 mg daily",
            "monitoring": "Monitor for bleeding"
        },
        "lisinopril": {
            "class": "ACE Inhibitor",
            "typical_dose": "10-40 mg daily",
            "monitoring": "Renal function, potassium"
        },
        "metformin": {
            "class": "Biguanide",
            "typical_dose": "500-2000 mg daily",
            "monitoring": "Renal function, vitamin B12"
        }
    }
    
    @classmethod
    def check_interaction(cls, drug1: str, drug2: str) -> Optional[Dict[str, Any]]:
        """
        Check for drug interactions between two medications.
        
        Args:
            drug1: First drug name
            drug2: Second drug name
        
        Returns:
            Interaction details or None if no interaction
        """
        drug1 = drug1.lower().strip()
        drug2 = drug2.lower().strip()
        
        # Check both orderings
        interaction = cls.DRUG_INTERACTIONS.get((drug1, drug2))
        if not interaction:
            interaction = cls.DRUG_INTERACTIONS.get((drug2, drug1))
        
        if interaction:
            logger.info(f"Drug interaction found: {drug1} + {drug2}")
        
        return interaction
    
    @classmethod
    def get_drug_info(cls, drug_name: str) -> Optional[Dict[str, Any]]:
        """Get information about a drug."""
        return cls.DRUG_INFO.get(drug_name.lower().strip())


def check_drug_interactions(medications: List[str]) -> Dict[str, Any]:
    """
    Tool: Check for drug interactions in a list of medications.
    
    Args:
        medications: List of medication names
    
    Returns:
        Dictionary with interaction results
    """
    try:
        interactions = []
        
        # Check all pairs
        for i in range(len(medications)):
            for j in range(i + 1, len(medications)):
                drug1 = medications[i]
                drug2 = medications[j]
                
                interaction = DrugDatabase.check_interaction(drug1, drug2)
                if interaction:
                    interactions.append({
                        "drug1": drug1,
                        "drug2": drug2,
                        **interaction
                    })
        
        result = {
            "status": "success",
            "medications_checked": len(medications),
            "interactions_found": len(interactions),
            "interactions": interactions,
            "safe": len(interactions) == 0
        }
        
        logger.info(f"Drug interaction check: {len(interactions)} interactions found")
        return result
    
    except Exception as e:
        logger.error(f"Drug interaction check failed: {e}")
        return {"status": "error", "message": str(e)}


def calculate_medication_dose(
    drug_name: str,
    patient_weight_kg: float,
    indication: str = "standard"
) -> Dict[str, Any]:
    """
    Tool: Calculate weight-based medication dosing.
    
    Args:
        drug_name: Name of medication
        patient_weight_kg: Patient weight in kilograms
        indication: Indication for therapy
    
    Returns:
        Dosing recommendation
    """
    try:
        # Simplified dosing calculations (example)
        dosing_formulas = {
            "heparin": {
                "bolus": 80,  # units/kg
                "infusion": 18,  # units/kg/hr
                "unit": "units"
            },
            "enoxaparin": {
                "dose": 1,  # mg/kg
                "frequency": "q12h",
                "unit": "mg"
            },
            "vancomycin": {
                "loading": 25,  # mg/kg
                "maintenance": 15,  # mg/kg
                "unit": "mg"
            }
        }
        
        drug_key = drug_name.lower().strip()
        if drug_key not in dosing_formulas:
            return {
                "status": "info",
                "message": f"No weight-based dosing formula available for {drug_name}. Consult drug reference."
            }
        
        formula = dosing_formulas[drug_key]
        
        if "bolus" in formula:
            bolus_dose = patient_weight_kg * formula["bolus"]
            infusion_rate = patient_weight_kg * formula["infusion"]
            
            return {
                "status": "success",
                "drug": drug_name,
                "patient_weight_kg": patient_weight_kg,
                "bolus_dose": f"{bolus_dose:.0f} {formula['unit']}",
                "infusion_rate": f"{infusion_rate:.0f} {formula['unit']}/hr",
                "note": "Adjust based on renal function and therapeutic monitoring"
            }
        else:
            dose = patient_weight_kg * formula.get("dose", formula.get("loading", 0))
            return {
                "status": "success",
                "drug": drug_name,
                "patient_weight_kg": patient_weight_kg,
                "recommended_dose": f"{dose:.1f} {formula['unit']}",
                "frequency": formula.get("frequency", "per dosing protocol"),
                "note": "Adjust based on renal function and therapeutic levels"
            }
    
    except Exception as e:
        logger.error(f"Dose calculation failed: {e}")
        return {"status": "error", "message": str(e)}


# ============================================================================
# Health Metrics Calculations
# ============================================================================

def calculate_bmi(weight_kg: float, height_cm: float) -> Dict[str, Any]:
    """
    Tool: Calculate Body Mass Index (BMI).
    
    Args:
        weight_kg: Weight in kilograms
        height_cm: Height in centimeters
    
    Returns:
        BMI calculation with interpretation
    """
    try:
        height_m = height_cm / 100
        bmi = weight_kg / (height_m ** 2)
        
        # BMI categories
        if bmi < 18.5:
            category = "Underweight"
            risk = "Increased risk of malnutrition, osteoporosis"
        elif 18.5 <= bmi < 25:
            category = "Normal weight"
            risk = "Low health risk"
        elif 25 <= bmi < 30:
            category = "Overweight"
            risk = "Increased risk of cardiovascular disease, diabetes"
        elif 30 <= bmi < 35:
            category = "Obese Class I"
            risk = "High risk of comorbidities"
        elif 35 <= bmi < 40:
            category = "Obese Class II"
            risk = "Very high risk of comorbidities"
        else:
            category = "Obese Class III"
            risk = "Extremely high risk of comorbidities"
        
        return {
            "status": "success",
            "bmi": round(bmi, 1),
            "category": category,
            "health_risk": risk,
            "ideal_weight_range_kg": (18.5 * height_m**2, 25 * height_m**2)
        }
    
    except Exception as e:
        logger.error(f"BMI calculation failed: {e}")
        return {"status": "error", "message": str(e)}


def assess_blood_pressure(systolic: int, diastolic: int) -> Dict[str, Any]:
    """
    Tool: Assess blood pressure reading.
    
    Args:
        systolic: Systolic blood pressure (mmHg)
        diastolic: Diastolic blood pressure (mmHg)
    
    Returns:
        Blood pressure assessment
    """
    try:
        # ACC/AHA 2017 Guidelines
        if systolic < 120 and diastolic < 80:
            category = "Normal"
            recommendation = "Maintain healthy lifestyle"
        elif 120 <= systolic < 130 and diastolic < 80:
            category = "Elevated"
            recommendation = "Lifestyle modifications recommended"
        elif 130 <= systolic < 140 or 80 <= diastolic < 90:
            category = "Stage 1 Hypertension"
            recommendation = "Lifestyle modifications + consider medication if high CVD risk"
        elif systolic >= 140 or diastolic >= 90:
            category = "Stage 2 Hypertension"
            recommendation = "Lifestyle modifications + medication therapy indicated"
        elif systolic >= 180 or diastolic >= 120:
            category = "Hypertensive Crisis"
            recommendation = "URGENT: Immediate medical attention required"
        else:
            category = "Invalid reading"
            recommendation = "Please recheck blood pressure"
        
        return {
            "status": "success",
            "systolic": systolic,
            "diastolic": diastolic,
            "category": category,
            "recommendation": recommendation
        }
    
    except Exception as e:
        logger.error(f"Blood pressure assessment failed: {e}")
        return {"status": "error", "message": str(e)}


# ============================================================================
# Patient Database Operations
# ============================================================================

class PatientDatabase:
    """Simulated patient database."""
    
    # Sample patient data
    PATIENTS = {
        "12345": {
            "id": "12345",
            "name": "John Doe",
            "age": 65,
            "gender": "Male",
            "weight_kg": 85,
            "height_cm": 175,
            "allergies": ["penicillin", "sulfa"],
            "current_medications": ["lisinopril", "metformin", "aspirin"],
            "conditions": ["Type 2 Diabetes", "Hypertension"],
            "last_visit": "2025-10-15"
        },
        "67890": {
            "id": "67890",
            "name": "Jane Smith",
            "age": 45,
            "gender": "Female",
            "weight_kg": 68,
            "height_cm": 165,
            "allergies": [],
            "current_medications": ["levothyroxine"],
            "conditions": ["Hypothyroidism"],
            "last_visit": "2025-11-01"
        }
    }
    
    @classmethod
    def get_patient(cls, patient_id: str) -> Optional[Dict[str, Any]]:
        """Get patient by ID."""
        return cls.PATIENTS.get(patient_id)
    
    @classmethod
    def check_allergy(cls, patient_id: str, substance: str) -> bool:
        """Check if patient has allergy to substance."""
        patient = cls.get_patient(patient_id)
        if not patient:
            return False
        
        return substance.lower() in [a.lower() for a in patient.get("allergies", [])]


def get_patient_info(patient_id: str) -> Dict[str, Any]:
    """
    Tool: Retrieve patient information from database.
    
    Args:
        patient_id: Patient ID
    
    Returns:
        Patient information
    """
    try:
        patient = PatientDatabase.get_patient(patient_id)
        
        if not patient:
            return {
                "status": "not_found",
                "message": f"Patient {patient_id} not found in database"
            }
        
        return {
            "status": "success",
            **patient
        }
    
    except Exception as e:
        logger.error(f"Failed to retrieve patient info: {e}")
        return {"status": "error", "message": str(e)}


def check_patient_allergies(patient_id: str, substances: List[str]) -> Dict[str, Any]:
    """
    Tool: Check patient allergies against a list of substances.
    
    Args:
        patient_id: Patient ID
        substances: List of substances to check
    
    Returns:
        Allergy check results
    """
    try:
        patient = PatientDatabase.get_patient(patient_id)
        
        if not patient:
            return {
                "status": "not_found",
                "message": f"Patient {patient_id} not found"
            }
        
        allergies = patient.get("allergies", [])
        matches = []
        
        for substance in substances:
            if substance.lower() in [a.lower() for a in allergies]:
                matches.append({
                    "substance": substance,
                    "documented_allergy": True,
                    "severity": "ALERT"
                })
        
        return {
            "status": "success",
            "patient_id": patient_id,
            "substances_checked": len(substances),
            "allergies_found": len(matches),
            "matches": matches,
            "safe": len(matches) == 0
        }
    
    except Exception as e:
        logger.error(f"Allergy check failed: {e}")
        return {"status": "error", "message": str(e)}


# ============================================================================
# Appointment Scheduling Tools
# ============================================================================

def schedule_appointment(
    patient_id: str,
    provider_name: str,
    date: str,
    time: str,
    appointment_type: str = "follow-up"
) -> Dict[str, Any]:
    """
    Tool: Schedule a patient appointment.
    
    Args:
        patient_id: Patient ID
        provider_name: Provider name
        date: Appointment date (YYYY-MM-DD)
        time: Appointment time (HH:MM)
        appointment_type: Type of appointment
    
    Returns:
        Appointment confirmation
    """
    try:
        # Simulate appointment creation
        appointment_id = f"APT-{datetime.now().strftime('%Y%m%d%H%M%S')}"
        
        return {
            "status": "success",
            "appointment_id": appointment_id,
            "patient_id": patient_id,
            "provider": provider_name,
            "date": date,
            "time": time,
            "type": appointment_type,
            "confirmation": f"Appointment scheduled successfully. ID: {appointment_id}",
            "reminder_sent": True
        }
    
    except Exception as e:
        logger.error(f"Appointment scheduling failed: {e}")
        return {"status": "error", "message": str(e)}


def check_appointment_availability(
    provider_name: str,
    date: str,
    preferred_times: List[str]
) -> Dict[str, Any]:
    """
    Tool: Check provider availability for appointments.
    
    Args:
        provider_name: Provider name
        date: Date to check (YYYY-MM-DD)
        preferred_times: List of preferred times
    
    Returns:
        Availability information
    """
    try:
        # Simulate availability check
        available_slots = []
        for time in preferred_times:
            # Simplified logic
            hour = int(time.split(':')[0])
            if 9 <= hour < 17:  # Business hours
                available_slots.append(time)
        
        return {
            "status": "success",
            "provider": provider_name,
            "date": date,
            "available_slots": available_slots,
            "has_availability": len(available_slots) > 0
        }
    
    except Exception as e:
        logger.error(f"Availability check failed: {e}")
        return {"status": "error", "message": str(e)}
