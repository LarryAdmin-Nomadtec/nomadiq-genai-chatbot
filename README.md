# 🐪 NomadIQ Bedrock Assistant

Enterprise AI Assistant powered by **Amazon Bedrock**, **LangChain**, **Streamlit**, and **AWS**.

![NomadIQ Bedrock Assistant](screenshots/Home_Page1.png)

---

## Overview

NomadIQ Bedrock Assistant is an enterprise-ready conversational AI application demonstrating how to build modern Generative AI solutions using **Amazon Bedrock**, **LangChain**, and **Streamlit**.

The application provides a clean enterprise interface that enables users to interact with foundation models hosted on Amazon Bedrock while maintaining conversational context during an active session.

This project was developed as part of the **NomadTec AI Portfolio** to showcase practical implementation of cloud-native Generative AI solutions, clean architecture, and AI product development best practices.

---

## Features

- 🤖 Enterprise AI conversational assistant
- ☁️ Amazon Bedrock integration
- 🔗 LangChain orchestration
- 💬 Multi-turn conversational experience
- 🎨 Modern Streamlit interface
- ⚡ Fast response generation
- 🔒 Secure AWS credential integration
- 📱 Responsive enterprise dashboard
- 🏗️ Modular frontend/backend architecture

---

## Technology Stack

| Layer | Technology |
|--------|------------|
| Frontend | Streamlit |
| Backend | Python |
| AI Framework | LangChain |
| Foundation Model | DeepSeek v3.2 (Amazon Bedrock) |
| Cloud | AWS |
| SDK | Boto3 |

---

## Architecture

```mermaid
graph TD

A[User]

A --> B[Streamlit Frontend]

B --> C[Backend Service]

C --> D[LangChain]

D --> E[Amazon Bedrock]

E --> F[DeepSeek v3.2]
```

---

## Project Structure

```text
NomadIQ_Bedrock_Assistant/

├── archive/
│   └── chatbot_legacy.py
│
├── assets/
│   └── nomadtec_logo.png
│
├── backend/
│   └── chatbot.py
│
├── docs/
│   ├── Architecture.md
│   ├── Product_Requirements.md
│   └── Sprint_Backlog.md
│
├── frontend/
│   └── main.py
│
├── screenshots/
│   ├── Home_Page1.png
│   └── Question_Demo1.png
│
├── tests/
│   └── test_bedrock.py
│
├── README.md
├── requirements.txt
├── LICENSE
└── .gitignore
```

---

## Getting Started

### Clone the repository

```bash
git clone https://github.com/LarryAdmin-Nomadtec/NomadIQ_Bedrock_Assistant.git
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
python -m streamlit run frontend/main.py
```

---

## Demo

### Home Screen

![Home Screen](screenshots/Home_Page1.png)

---

### Example Conversation

![Conversation Example](screenshots/Question_Demo1.png)

---

## Example Questions

- What is Retrieval-Augmented Generation (RAG)?
- Explain Amazon Bedrock.
- What is a Large Language Model?
- Compare Claude and DeepSeek.
- Explain vector embeddings.
- How does LangChain work?

---

## Skills Demonstrated

- Amazon Bedrock
- LangChain
- Python
- Streamlit
- AWS
- Generative AI
- Prompt Engineering
- LLM Integration
- Enterprise AI Architecture
- AI Product Development
- Cloud AI Solutions

---

## Future Enhancements

- Retrieval-Augmented Generation (RAG)
- Amazon Bedrock Knowledge Bases
- Amazon OpenSearch
- Persistent conversation memory
- Authentication
- File upload
- PDF document question answering
- Prompt management
- Amazon Bedrock Guardrails
- Docker deployment
- AWS cloud deployment

---

## Documentation

Additional project documentation is available in the **docs/** directory:

- Architecture
- Product Requirements
- Sprint Backlog

---

## License

MIT License

---

## Author

**Larry Dana Gaither**

Founder — NomadTec LLC

**Transforming Vision into Digital Reality**

© 2026 NomadTec LLC. This repository is provided as a professional portfolio demonstration.