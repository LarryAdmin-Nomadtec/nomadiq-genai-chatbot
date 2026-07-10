# Architecture

## NomadIQ Bedrock Assistant

## Overview

NomadIQ Bedrock Assistant is a lightweight enterprise conversational AI application built with Streamlit, LangChain, Amazon Bedrock, and Python.

The application separates the user interface from the AI backend so the solution is easier to maintain, test, and extend.

## High-Level Architecture

```text
User
  |
  v
Streamlit Frontend
frontend/app.py
  |
  v
Backend Service
backend/chatbot.py
  |
  v
LangChain Orchestration
  |
  v
Amazon Bedrock Runtime
  |
  v
DeepSeek v3.2 Foundation Model

Core Components

Frontend

Location: frontend/app.py
Responsibilities:
Display the NomadTec-branded interface
Capture user prompts
Maintain chat history in Streamlit session state
Display user and assistant messages
Provide New Chat and Clear Conversation controls
Send prompts to the backend

Backend

Location: backend/chatbot.py
Responsibilities:
Configure the Amazon Bedrock model connection
Invoke DeepSeek v3.2 through ChatBedrockConverse
Format user messages
Return model responses to the frontend
Provide the conversation functions used by the Streamlit application

AI Orchestration

Technology: LangChain
Responsibilities:
Provide the Bedrock chat model integration
Standardize message handling
Support future conversation-memory and orchestration capabilities

Foundation Model

Provider: Amazon Bedrock
Model: DeepSeek v3.2
Current model settings include:
Low temperature for consistent responses
Controlled maximum output tokens
AWS credentials profile authentication

Request Flow

The user enters a prompt in the Streamlit interface.
frontend/app.py captures the prompt.
The frontend calls backend/chatbot.py.
The backend sends the formatted message to Amazon Bedrock.
DeepSeek v3.2 generates a response.
The backend returns the response content.
Streamlit displays the response and stores it in the visible chat history.


Project Structure

NomadIQ_Bedrock_Assistant/
├── assets/
│   └── nomadtec_logo.png
├── backend/
│   └── chatbot.py
├── docs/
│   ├── Architecture.md
│   ├── Product_Requirements.md
│   └── Sprint_Backlog.md
├── frontend/
│   └── app.py
├── screenshots/
│   ├── Home_Page1.png
│   └── Question_Demo1.png
├── tests/
│   └── test_bedrock.py
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt

Security

AWS credentials are not hardcoded in the repository.
The application uses the local AWS credentials profile.
Secrets and environment files are excluded through .gitignore.
No client or proprietary data is included.

Current Limitations

Conversation history is stored only for the active Streamlit session.
The application does not use a vector database or RAG pipeline.
Authentication and persistent storage are not currently implemented.
Model responses depend on the model's training knowledge and may contain inaccuracies.

Future Architecture Enhancements

Potential future improvements include:
Amazon Bedrock Guardrails
Persistent conversation history
User authentication
Bedrock Knowledge Bases
Retrieval-Augmented Generation
Amazon OpenSearch Serverless
Prompt management
Cloud deployment
Logging and monitoring