# AI-Powered Asset Management System

A full-stack **AI-powered Asset Management System** designed to manage employees, assets, categories, asset issues, returns, and asset lifecycle operations through a web application and a natural-language AI assistant.

The project combines a **React.js frontend**, **Node.js/Express backend**, **PostgreSQL database**, and a separate **Python AI Agent** that processes natural-language and voice commands.

---

## 🚀 Key Features

### 📊 Asset Management

- Create and manage assets
- Track asset serial numbers
- Store manufacturer and model information
- Track purchase date and purchase price
- Manage warranty information
- Track asset status
- Manage asset lifecycle

### 👨‍💼 Employee Management

- Add employees
- Update employee information
- Search employees
- Activate/deactivate employees
- Validate employee information
- Prevent duplicate employee records

### 🗂️ Category Management

- Create asset categories
- Edit categories
- Search categories
- Normalize category names
- Prevent duplicate categories

### 📦 Asset Issue & Return

- Issue assets to employees
- Track currently issued assets
- Maintain issue history
- Return assets
- Update asset status after return
- Track asset lifecycle

### ♻️ Asset Lifecycle

Assets can move through different states such as:

```text
IN STOCK
   │
   ▼
ISSUED
   │
   ├──────────────► REPAIR
   │
   ▼
RETURNED
   │
   ▼
IN STOCK
   │
   ▼
SCRAPPED
```

---

# 🤖 AI Agent

The main feature that differentiates this project from a traditional asset-management application is the **AI Agent**.

Instead of requiring users to navigate through multiple pages and manually perform every operation, the AI Agent can interpret natural-language commands and convert them into structured actions.

### Example Commands

```text
Open employees

Show all assets

Go to categories

Show issue history

Find employee Rahul

Show issued assets

Issue the laptop to Rahul
```

The AI Agent processes these requests through a structured pipeline before executing an operation.

---

# 🧠 AI Processing Pipeline

```text
                    User
                     │
                     ▼
             Voice / Text Input
                     │
                     ▼
              Speech Recognition
                     │
                     ▼
             Correction Service
                     │
                     ▼
               Intent Detection
                     │
                     ▼
              Entity Extraction
                     │
                     ▼
                Normalization
                     │
                     ▼
                 Validation
                     │
                     ▼
              Workflow / Action
                     │
                     ▼
              Execution Service
                     │
                     ▼
             Asset Management API
```

Each stage has a specific responsibility.

---

## 🔎 Intent Detection

The AI Agent identifies what the user is trying to accomplish.

For example:

```text
User:
"Show me the employees"
```

can be interpreted as:

```text
Intent:
VIEW_EMPLOYEES
```

Another example:

```text
User:
"Issue the laptop to Rahul"
```

can be interpreted as:

```text
Intent:
ISSUE_ASSET

Entities:
Asset → Laptop
Employee → Rahul
```

---

# 🧩 AI Agent Services

The AI Agent is organized into independent services.

| Service | Responsibility |
|---|---|
| `correction_service.py` | Corrects speech/text input |
| `intent_service.py` | Determines user intent |
| `extraction_service.py` | Extracts entities and parameters |
| `normalizer_service.py` | Normalizes extracted information |
| `validation_service.py` | Validates AI-generated operations |
| `execution_service.py` | Executes validated operations |
| `workflow_service.py` | Handles multi-step workflows |
| `pipeline_service.py` | Coordinates the complete pipeline |

This separation makes the AI system easier to test, debug, and extend.

---

# 🎙️ Voice Assistant

The AI Agent also contains a voice-processing pipeline.

```text
Microphone
    │
    ▼
Voice Input
    │
    ▼
Speech-to-Text
    │
    ▼
Text Correction
    │
    ▼
Intent Detection
    │
    ▼
Entity Extraction
    │
    ▼
Validation
    │
    ▼
Action
```

Relevant components include:

```text
ai_agent/
├── speech/
│   ├── microphone.py
│   ├── voice_pipeline.py
│   └── whisper_service.py
```

---

# 🏗️ System Architecture

```text
                       ┌───────────────┐
                       │     User      │
                       └───────┬───────┘
                               │
                     Text / Voice Command
                               │
                               ▼
                 ┌────────────────────────┐
                 │      React Frontend     │
                 └───────────┬────────────┘
                             │
                             │ HTTP / REST API
                             ▼
                 ┌────────────────────────┐
                 │   Node.js / Express    │
                 │        Backend         │
                 └───────────┬────────────┘
                             │
                ┌────────────┴────────────┐
                │                         │
                ▼                         ▼
       ┌─────────────────┐       ┌─────────────────┐
       │   PostgreSQL    │       │    Python AI    │
       │    Database     │       │      Agent      │
       └─────────────────┘       └────────┬────────┘
                                         │
                              AI Processing Pipeline
```

---

# 📁 Project Structure

```text
Asset_Management_with_AIAgent/
│
├── ai_agent/
│   ├── app.py
│   ├── config.py
│   ├── validation.py
│   │
│   ├── llm/
│   │   └── qwen_client.py
│   │
│   ├── prompts/
│   │   ├── correction.txt
│   │   ├── intent_prompt.txt
│   │   ├── response_prompt.txt
│   │   ├── system_prompt.txt
│   │   └── workflow_prompt.txt
│   │
│   ├── routes/
│   │   └── process.py
│   │
│   ├── schemas/
│   │   ├── asset.py
│   │   ├── category.py
│   │   ├── employee.py
│   │   ├── issue.py
│   │   └── scrape.py
│   │
│   ├── services/
│   │   ├── correction_service.py
│   │   ├── execution_service.py
│   │   ├── extraction_service.py
│   │   ├── intent_service.py
│   │   ├── normalizer_service.py
│   │   ├── pipeline_service.py
│   │   ├── validation_service.py
│   │   └── workflow_service.py
│   │
│   ├── speech/
│   │   ├── microphone.py
│   │   ├── voice_pipeline.py
│   │   └── whisper_service.py
│   │
│   ├── requirements.txt
│   ├── test_llm.py
│   ├── test_pipline.py
│   └── test_voice.py
│
├── asset_management/
│   ├── config/
│   ├── controllers/
│   ├── database/
│   ├── frontend/
│   ├── migrations/
│   ├── models/
│   ├── public/
│   ├── routes/
│   ├── services/
│   ├── views/
│   ├── app.js
│   ├── package.json
│   └── package-lock.json
│
├── package.json
├── package-lock.json
└── .gitignore
```

---

# 🛠️ Technology Stack

## Frontend

- React.js
- JavaScript
- HTML
- CSS
- Vite
- Axios
- React Router

## Backend

- Node.js
- Express.js
- Sequelize
- PostgreSQL
- REST APIs
- Multer

## AI Agent

- Python
- LLM-based intent processing
- Speech-to-text processing
- Natural-language processing
- Entity extraction
- Validation pipeline
- Workflow processing

## Database

- PostgreSQL

## Development

- Git
- GitHub
- VS Code
- npm
- Python virtual environment

---

# 🗄️ Database Architecture

The application uses PostgreSQL as the primary database.

Conceptually:

```text
Employee
   │
   │
   ▼
Asset Issue
   │
   ▼
Asset
   │
   ▼
Category
```

The Node.js backend communicates with PostgreSQL through Sequelize ORM.

Database configuration is handled through environment variables.

---

# ⚙️ Environment Configuration

### Node.js Backend

Create a `.env` file:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=asset_management
DB_USER=postgres
DB_PASSWORD=your_password
```

### AI Agent

Configure the required AI/LLM settings according to the local environment and the existing AI Agent configuration.

> Do not commit `.env` files, API keys, passwords, model credentials, or other secrets to GitHub.

---

# ▶️ Running the Project

## 1. Clone the repository

```bash
git clone https://github.com/Abishekrz/Asset_Management_with_AIAgent.git
```

```bash
cd Asset_Management_with_AIAgent
```

---

## 2. Start the Node.js Application

```bash
cd asset_management
```

Install dependencies:

```bash
npm install
```

Configure the PostgreSQL `.env` file.

Start the backend:

```bash
npm start
```

For development:

```bash
npm run dev
```

---

## 3. Start the React Frontend

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Run the development server:

```bash
npm run dev
```

---

## 4. Start the AI Agent

Open another terminal:

```bash
cd ai_agent
```

Create and activate a Python virtual environment.

### Windows

```powershell
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the AI Agent according to the configuration in `app.py`.

---

# 🔄 Example AI Request

A typical request flows through the system as follows:

```text
User:
"Show me the assets assigned to Rahul"
```

### Step 1 — Input

```text
Show me the assets assigned to Rahul
```

### Step 2 — Intent

```text
VIEW_ISSUED_ASSETS
```

### Step 3 — Entity Extraction

```text
Employee:
Rahul
```

### Step 4 — Normalization

The extracted employee name is normalized against the application's available entities.

### Step 5 — Validation

The AI Agent verifies that the requested operation and parameters are valid.

### Step 6 — Execution

The validated operation is passed to the appropriate backend/API operation.

### Step 7 — Response

The result is returned to the user in a natural-language response.

---

# 🔐 Validation-First AI Architecture

The AI Agent does not directly execute every generated instruction.

The pipeline follows:

```text
AI Output
    │
    ▼
Extraction
    │
    ▼
Normalization
    │
    ▼
Validation
    │
    ├── Invalid ──► Reject / Correct
    │
    ▼
Execution
```

This helps prevent malformed AI output from directly reaching application operations.

---

# 🧪 Testing

The AI Agent contains test files for different components:

```text
test_llm.py
test_pipline.py
test_voice.py
```

These can be used to test:

- LLM processing
- AI pipeline execution
- Voice processing

---

# 🎯 Project Objective

The objective of this project is to combine a conventional enterprise asset-management system with an AI interface.

Instead of relying only on traditional UI navigation, users can interact with the system using natural-language commands.

The project demonstrates:

- Full-stack application development
- REST API development
- PostgreSQL database integration
- React frontend development
- Python service development
- AI pipeline design
- Voice interaction
- Input validation
- Service-based architecture

---

# 🔮 Future AWS Deployment

The current application is designed to be extended toward a cloud architecture.

Potential AWS components include:

```text
React Frontend
       │
       ▼
      ALB
       │
       ▼
 ECS / Fargate
       │
 ┌─────┼───────────┐
 │     │           │
 ▼     ▼           ▼
RDS   Redis      S3
 │
 ▼
PostgreSQL

Additional services:
- IAM
- CloudWatch
- SNS
- SQS
- OpenSearch
```

These services can be introduced incrementally without changing the core application architecture.

---

# 📌 Current Status

### Application

- React frontend implemented
- Node.js backend implemented
- PostgreSQL integration implemented
- Asset management functionality implemented
- Employee management implemented
- Category management implemented
- Issue/return functionality implemented

### AI Agent

- Python AI Agent implemented
- Intent processing pipeline implemented
- Entity extraction implemented
- Normalization implemented
- Validation implemented
- Execution/workflow services implemented
- Voice pipeline implemented

### Cloud

AWS deployment is currently being developed separately.

---

# 👨‍💻 Author

**Abishek R S**

B.Tech – Information Technology

GitHub: https://github.com/Abishekrz

---

# 📌 Repository

**AI-Powered Asset Management System**

https://github.com/Abishekrz/Asset_Management_with_AIAgent
