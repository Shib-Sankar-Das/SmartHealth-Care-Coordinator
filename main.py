"""
SmartHealth Care Coordinator - Main Entry Point

This is the main application file that initializes and runs the 
SmartHealth Care Coordinator multi-agent system.

Usage:
    python main.py

Author: Your Name
Date: November 2025
License: Apache 2.0
"""

import os
import sys
import logging
from pathlib import Path
from typing import Optional
from dotenv import load_dotenv

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from agents.orchestrator import create_orchestrator_agent
from config.settings import Settings
from utils.logger import setup_logger
from services.session_service import SessionManager

# Load environment variables
load_dotenv()

# Setup logging
logger = setup_logger(__name__)


class SmartHealthApp:
    """Main application class for SmartHealth Care Coordinator."""
    
    def __init__(self):
        """Initialize the SmartHealth application."""
        self.settings = Settings()
        self.session_manager = SessionManager()
        self.agent = None
        
        logger.info("SmartHealth Care Coordinator initialized")
        logger.info(f"Using model: {self.settings.GEMINI_MODEL}")
    
    def initialize_agent(self):
        """Initialize the orchestrator agent."""
        try:
            from google import genai
            from google.genai import types
            
            # Initialize Gemini client with v1alpha API for gemini-2.0-flash-exp
            client = genai.Client(
                api_key=self.settings.GEMINI_API_KEY,
                http_options={'api_version': 'v1alpha'}
            )
            
            # Create orchestrator agent
            self.agent = create_orchestrator_agent(
                client=client,
                model=self.settings.GEMINI_MODEL,
                session_manager=self.session_manager
            )
            
            logger.info("Orchestrator agent initialized successfully")
            return True
            
        except Exception as e:
            logger.error(f"Failed to initialize agent: {e}")
            return False
    
    def run_interactive(self):
        """Run the application in interactive CLI mode."""
        print("=" * 70)
        print("🏥 SmartHealth Care Coordinator")
        print("   AI-Powered Patient Care Management System")
        print("=" * 70)
        print()
        print("Welcome! I'm your healthcare AI assistant.")
        print("I can help with:")
        print("  • Medication management and drug interaction checks")
        print("  • Appointment scheduling and reminders")
        print("  • Personalized health recommendations")
        print("  • Patient record management")
        print()
        print("Type 'quit', 'exit', or 'bye' to end the session.")
        print("=" * 70)
        print()
        
        # Create a new session
        session_id = self.session_manager.create_session()
        logger.info(f"Started interactive session: {session_id}")
        
        try:
            while True:
                # Get user input
                user_input = input("\n🩺 You: ").strip()
                
                if not user_input:
                    continue
                
                # Check for exit commands
                if user_input.lower() in ['quit', 'exit', 'bye', 'goodbye']:
                    print("\n👋 Thank you for using SmartHealth Care Coordinator!")
                    print("   Stay healthy and take care!")
                    break
                
                # Process the query
                try:
                    response = self.agent.query(
                        user_input,
                        session_id=session_id
                    )
                    
                    print(f"\n🤖 Agent: {response.text}")
                    
                    # Log the interaction
                    logger.info(f"Query processed successfully for session {session_id}")
                    
                except Exception as e:
                    logger.error(f"Error processing query: {e}")
                    print(f"\n❌ Error: Unable to process your request. Please try again.")
                    print(f"   Details: {str(e)}")
        
        except KeyboardInterrupt:
            print("\n\n👋 Session interrupted. Goodbye!")
        
        finally:
            # Save session
            self.session_manager.save_session(session_id)
            logger.info(f"Session {session_id} saved and closed")
    
    def run_demo(self):
        """Run predefined demo scenarios."""
        print("=" * 70)
        print("🏥 SmartHealth Care Coordinator - Demo Mode")
        print("=" * 70)
        print()
        
        demo_queries = [
            "What are the drug interactions for a patient taking Warfarin and Aspirin?",
            "Schedule an appointment for John Doe next Tuesday at 2 PM with Dr. Smith",
            "Provide health recommendations for a patient with BMI 32 and pre-diabetes",
            "Check if there are any medication allergies for patient ID 12345"
        ]
        
        session_id = self.session_manager.create_session()
        
        for i, query in enumerate(demo_queries, 1):
            print(f"\n{'='*70}")
            print(f"Demo Query {i}/{len(demo_queries)}")
            print(f"{'='*70}")
            print(f"\n🩺 User: {query}")
            
            try:
                response = self.agent.query(query, session_id=session_id)
                print(f"\n🤖 Agent: {response.text}")
            except Exception as e:
                print(f"\n❌ Error: {str(e)}")
            
            print()
            input("Press Enter to continue to next demo...")
        
        print("\n" + "="*70)
        print("Demo completed!")
        print("="*70)
        
        self.session_manager.save_session(session_id)
    
    def run(self, mode: str = "interactive"):
        """
        Run the application.
        
        Args:
            mode: 'interactive' for CLI mode, 'demo' for demo mode
        """
        if not self.initialize_agent():
            logger.error("Failed to initialize agent. Exiting...")
            return False
        
        if mode == "demo":
            self.run_demo()
        else:
            self.run_interactive()
        
        return True


def main():
    """Main entry point."""
    # Check for API key
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or api_key == "your_gemini_api_key_here":
        print("❌ Error: GEMINI_API_KEY not configured!")
        print()
        print("Please follow these steps:")
        print("1. Get your API key from: https://ai.google.dev/")
        print("2. Copy .env.example to .env")
        print("3. Add your API key to the .env file")
        print()
        print("Example:")
        print("  GEMINI_API_KEY=AIzaSy...")
        sys.exit(1)
    
    # Create and run the application
    app = SmartHealthApp()
    
    # Check command line arguments for demo mode
    mode = "demo" if "--demo" in sys.argv else "interactive"
    
    try:
        app.run(mode=mode)
    except Exception as e:
        logger.error(f"Application error: {e}")
        print(f"\n❌ Fatal error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
