🤖 Multi-Agent Task Automation System

An intelligent AI-powered system that automates complex tasks through collaboration between six specialized AI agents. The system plans tasks, gathers information, executes operations, reviews outputs, creates visual representations, and generates downloadable PDF reports.

Built with: Python | LangGraph | LangChain | Groq API | Streamlit

---

📌 Project Overview

The Multi-Agent Task Automation System is designed to simplify complex task execution using multiple AI agents working together in a structured workflow.

Each agent performs a specific responsibility and shares information with other agents to produce organized, reviewed, and downloadable results.

The system integrates Groq API for LLM-powered processing and Streamlit for an interactive user interface.

✨ Key Features

- 🤖 Six Specialized AI Agents: Separate agents collaborate to complete tasks.
- 🧠 Intelligent Task Planning: Breaks complex user goals into manageable subtasks.
- 🔍 Information Research: Collects and organizes relevant information.
- ⚙️ Automated Execution: Processes tasks and generates outputs.
- ✅ Quality Review: Evaluates generated results and provides feedback.
- 🖼️ Image Representation: Creates visual representations of the four core AI agents.
- 📄 PDF Report Generation: Combines agent outputs and visuals into a downloadable PDF.
- 🔄 Retry Mechanism: Supports improvements when the reviewer identifies issues.
- 📊 Interactive Dashboard: Displays task execution and generated results.

🧠 Our Six AI Agents

1. Planner Agent

Creates a task execution plan by analyzing the user's goal and dividing it into smaller subtasks.

2. Researcher Agent

Collects and organizes relevant information to support task execution.

3. Executor Agent

Processes the planned task and generates the required output.

4. Reviewer Agent

Reviews the final output, checks its quality, and provides feedback for improvement.

5. Image Representation Agent

Creates an image representation of the four core AI agents: Planner, Researcher, Executor, and Reviewer.

6. PDF Report Agent

Compiles all agent outputs and visual representations into a downloadable PDF report.

🏗️ System Architecture

                 USER INPUT
                     |
                     v
               PLANNER AGENT
                     |
                     v
              RESEARCHER AGENT
                     |
                     v
               EXECUTOR AGENT
                     |
                     v
               REVIEWER AGENT
                     |
              +------+------+
              |             |
             PASS           FAIL
              |             |
              v             v
          APPROVED        RETRY
              |             |
              |<------------+
              |
        +-----+------------------+
        |                        |
        v                        v
 IMAGE REPRESENTATION       FINAL OUTPUT
        AGENT                    |
        |                        |
        +-----------+------------+
                    |
                    v
              PDF REPORT AGENT
                    |
                    v
             DOWNLOADABLE PDF

🛠️ Technologies Used

Technology| Purpose
Python| Core programming language
LangGraph| Agent workflow orchestration
LangChain| LLM integration
Groq API| AI model inference
Streamlit| Interactive web interface
Pydantic| Data validation
Python-dotenv| Environment variable management
PDF generation library| Creating downloadable PDF reports

📂 Project Structure

Multi-Agent-Task-Automation-System/
│
├── agents/
│   ├── __init__.py
│   ├── planner.py
│   ├── researcher.py
│   ├── executor.py
│   ├── reviewer.py
│   ├── image_representation.py
│   └── pdf_report.py
│
├── config/
│   ├── __init__.py
│   └── settings.py
│
├── core/
│   ├── __init__.py
│   └── state.py
│
├── orchestrator/
│   ├── __init__.py
│   └── graph.py
│
├── tools/
├── utils/
├── generated/
│
├── app.py
├── main.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md

Note: This is a suggested structure. Adjust filenames and folders to match your actual implementation.

⚙️ Installation and Setup

Step 1: Clone the Repository

git clone https://github.com/YOUR-USERNAME/Multi-Agent-Task-Automation-System.git

Step 2: Navigate to the Project Folder

cd Multi-Agent-Task-Automation-System

Step 3: Create a Virtual Environment

python -m venv .venv

Activate the virtual environment on Windows:

.venv\Scripts\activate

Step 4: Install Dependencies

pip install -r requirements.txt

Step 5: Configure Groq API

Create a ".env" file in the root project directory.

Add your Groq API credentials:

GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=your_supported_groq_model

Get your API key from:

https://console.groq.com/

Security: Never upload your ".env" file or expose your API key on GitHub.

Step 6: Run the Application

streamlit run app.py

The application will open in your web browser.

💻 How to Use

1. Start the Streamlit application.
2. Enter your task or goal.
3. Submit the task for processing.
4. The Planner Agent creates an execution plan.
5. The Researcher Agent gathers relevant information.
6. The Executor Agent processes the task.
7. The Reviewer Agent evaluates the generated output.
8. The Image Representation Agent creates a visual representation of the four core agents.
9. The PDF Report Agent compiles the results and visuals.
10. Download the final PDF report.

📄 Generated Outputs

The application is designed to provide:

- Task execution plans.
- Research summaries.
- Generated task results.
- Reviewer feedback.
- Image representation of the four core agents.
- Downloadable PDF reports containing agent outputs and visuals.

🔮 Future Enhancements

- Long-term memory for AI agents.
- Real-time web research integration.
- Advanced agent collaboration.
- Improved task evaluation and performance monitoring.
- Persistent storage using databases.
- Enhanced visual reporting.
- More specialized AI agents.

🎯 Project Objective

To develop an intelligent multi-agent automation framework that demonstrates how specialized AI agents can collaborate to plan, research, execute, review, visualize, and document complex tasks with minimal user intervention.

👨‍💻 Author

Govinda Reddy Manne

B.Tech – Computer Science and Engineering (Ai&DS)

https://github.com/Govindareddymanne
