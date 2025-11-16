---
title: SmartHealth Care Coordinator
emoji: 🏥
colorFrom: blue
colorTo: green
sdk: gradio
sdk_version: 4.0.0
app_file: app.py
pinned: false
license: apache-2.0
tags:
  - healthcare
  - medical
  - ai-agents
  - multi-agent
  - gemini
  - kaggle
short_description: AI-powered multi-agent healthcare assistant system
---

# 🏥 SmartHealth Care Coordinator

An intelligent multi-agent healthcare assistance system built with Google's Agent Development Kit (ADK) and Gemini 2.0 Flash.

## 🎯 Features

### 💊 Medication Safety Agent
- **Drug Interaction Checking**: Identifies dangerous medication combinations
- **Dosage Calculations**: Computes safe medication doses based on patient weight
- **Allergy Verification**: Checks patient allergies before prescribing

### 📅 Appointment Scheduling Agent
- **Intelligent Booking**: Schedules appointments with conflict detection
- **Availability Checking**: Shows open time slots
- **Calendar Management**: Handles rescheduling and cancellations

### 🩺 Health Advisor Agent
- **BMI Calculations**: Computes Body Mass Index with health category
- **Blood Pressure Assessment**: Evaluates BP readings using ACC/AHA guidelines
- **Personalized Recommendations**: Evidence-based health advice
- **Web Search Integration**: Latest medical information via Google Search

## 🚀 How to Use

Simply type your healthcare-related query in the chat interface. The orchestrator agent will automatically route your request to the appropriate specialist agent.

### Example Queries

```
💊 "Check drug interactions between warfarin and aspirin"
📅 "Schedule an appointment for patient P001 with Dr. Smith on Monday at 2 PM"
🩺 "Calculate BMI for 70kg weight and 175cm height"
🩺 "Assess blood pressure reading 140/90"
💊 "What are the allergies for patient P001?"
🩺 "What's a healthy diet for high blood pressure?"
```

## 🏗️ Architecture

**Hierarchical Multi-Agent System**:
- **1 Orchestrator Agent**: Routes queries and coordinates responses
- **3 Specialized Agents**: Domain experts with custom tools
- **8+ Custom Medical Tools**: Drug checking, BMI calc, scheduling, etc.
- **Session Management**: Maintains conversation context and history
- **Structured Logging**: Full observability and audit trails

## 🛠️ Technology Stack

- **Framework**: Google Agent Development Kit (ADK) v0.5.0+
- **LLM**: Google Gemini 2.0 Flash Experimental
- **UI**: Gradio 4.0+
- **Language**: Python 3.10+
- **Data Validation**: Pydantic v2
- **Storage**: SQLite (sessions), JSON (persistence)

## 🎓 Project Context

This system was built as the capstone project for **Kaggle's 5-Day AI Agents Intensive Course** (December 2024), competing in the "**Agents for Good**" track.

**Goals**:
- Demonstrate practical application of multi-agent systems
- Solve real healthcare challenges through AI
- Showcase best practices: tools, sessions, observability, evaluation
- Reduce healthcare provider administrative burden

## ⚠️ Important Disclaimer

**This is a demonstration system for educational purposes only.**

❌ **NOT intended for actual medical use**  
❌ **NOT a substitute for professional medical advice**  
❌ **NOT HIPAA compliant** (demo data only)  
❌ **NOT validated for clinical decision-making**  

Always consult qualified healthcare professionals for medical advice, diagnosis, or treatment.

## 📚 Documentation

- [Full Documentation](https://github.com/Shib-Sankar-Das/SmartHealth-Care-Coordinator)
- [Architecture Guide](https://github.com/Shib-Sankar-Das/SmartHealth-Care-Coordinator/blob/main/ARCHITECTURE.md)
- [Deployment Guide](https://github.com/Shib-Sankar-Das/SmartHealth-Care-Coordinator/blob/main/DEPLOYMENT.md)
- [Quickstart Guide](https://github.com/Shib-Sankar-Das/SmartHealth-Care-Coordinator/blob/main/QUICKSTART.md)

## 🏆 Kaggle Competition

Part of the [Google - Intensive Capstone Project](https://www.kaggle.com/competitions/agents-intensive-capstone-project)

## 📄 License

Apache 2.0 - See [LICENSE](https://github.com/YOUR_USERNAME/SmartHealth-Care-Coordinator/blob/main/LICENSE) file

## 🙏 Acknowledgments

- **Kaggle & Google** for the AI Agents Intensive Course
- **Google Gemini Team** for the powerful LLM
- **ADK Team** for the agent development framework
- **Gradio Team** for the excellent UI framework

---

**Built with ❤️ for the Kaggle AI Agents Intensive Capstone**

⭐ [Star on GitHub](https://github.com/Shib-Sankar-Das/SmartHealth-Care-Coordinator) |
🐛 [Report Issues](https://github.com/Shib-Sankar-Das/SmartHealth-Care-Coordinator/issues) |
🤝 [Contribute](https://github.com/Shib-Sankar-Das/SmartHealth-Care-Coordinator/blob/main/CONTRIBUTING.md)
