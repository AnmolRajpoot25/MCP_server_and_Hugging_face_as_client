# 🚀 MCP Server with Hugging Face Client (SSE-based)

This project implements a **Model Context Protocol (MCP) server** using **Server-Sent Events (SSE)** and a **client powered by Hugging Face APIs**.

It demonstrates how to:

* Build an async MCP server using Starlette + Uvicorn
* Expose tools (like command execution & math operations)
* Connect a client via SSE
* Integrate LLM (Hugging Face) for intelligent responses

---

## 🏗️ Architecture

Client (HF LLM)
↓
SSE Connection (/sse)
↓
MCP Server (FastMCP)
↓
Tools (@mcp.tool)

---

## ⚙️ Features

* 🔄 Real-time communication using SSE
* 🧠 Hugging Face LLM integration
* 🛠️ Custom MCP tools:

  * `add_numbers`
  * `run_command`
* ⚡ Async backend (Starlette + Uvicorn)
* 🐳 Dockerized server

---

## 📦 Tech Stack

* Python
* FastMCP
* Starlette
* Uvicorn
* Hugging Face Inference API
* Docker

---

## 🚀 Getting Started

### 1️⃣ Clone the repo

```bash
git clone https://github.com/your-username/MCP_server_and_Hugging_face_as_client.git
cd MCP_server_and_Hugging_face_as_client
```

---

### 2️⃣ Setup environment

```bash
python -m venv .venv
source .venv/bin/activate  # (Windows: .venv\Scripts\activate)

pip install -r requirements.txt
```

---

### 3️⃣ Add environment variables

Create `.env` file:

```
HF_API_KEY=your_huggingface_api_key
```

---

### 4️⃣ Run MCP Server

```bash
python terminal_server_sse/terminal_server_sse.py
```

---

### 5️⃣ Run Client

```bash
python client/client_sse.py http://localhost:8081/sse
```

---

## 💬 Example Usage

```
add 2 3
→ Tool Result: 5

cmd dir
→ Executes shell command

Explain Docker
→ Response from Hugging Face model
```

---

## 🐳 Docker Setup

### Build image

```bash
docker build -t terminal_server_sse .
```

### Run container

```bash
docker run -p 8081:8081 terminal_server_sse
```

---

## ⚠️ Security Note

The `run_command` tool executes shell commands:

* ⚠️ Avoid using in production without sanitization
* ⚠️ Potential command injection risk

---

## 🚀 Future Improvements

* 🔹 Automatic tool calling using LLM
* 🔹 Frontend UI (React)
* 🔹 Authentication layer
* 🔹 Deployment on cloud (AWS/GCP)

---

## 📜 License

Apache 2.0

---

## 👨‍💻 Author

Anmol Rajpoot
CSE @ IIIT Bhopal
AI/ML | LLM | Systems Builder
