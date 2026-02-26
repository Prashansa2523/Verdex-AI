# 🌍 Verdex AI – Environmental Intelligence Platform

Professional Sustainability Monitoring & Optimization Engine for the Pathway Hackathon.

## 🚀 Overview
Verdex AI is an enterprise-grade platform that ingests streaming environmental data to provide real-time insights into carbon footprint, air quality, and sustainability performance. It uses **Pathway** as the core streaming intelligence layer to compute metrics, detect anomalies, and power an AI-driven RAG (Retrieval-Augmented Generation) assistant.

## 🏗 Architecture
- **Ingestion**: `stream_generator.py` simulates high-frequency environmental sensors on port `8002`.
- **Processing Layer**: `pathway_pipeline.py` (Pathway) processes the stream on port `8001` (Snapshots).
- **API Layer**: `main.py` (FastAPI) provides high-level endpoints on port `8080`.
- **Frontend**: React-based multi-page dashboard with **Firebase Authentication** and **Recharts** visualization.

## 🛠 Tech Stack
- **Backend**: Python, Pathway, FastAPI, Uvicorn, Pydantic.
- **Frontend**: React, React Router, Recharts, Framer Motion, Lucide Icons, Axios.
- **Cloud**: Firebase (Auth & Firestore).

## 📋 Hackathon Compliance (Pathway)
- [x] **Real-time Streaming**: Data flows from the generator to Pathway (8002) and onto the dashboard (8080) every 2 seconds.
- **Streaming Processing**: Every metric on the dashboard is derived from a live Pathway stream processing window.
- **Anomaly Detection**: Pathway triggers real-time alerts without external databases or polling.
- **AI Reasoning**: Pathway's state is indexed to provide context for the AI Chatbot (RAG implementation).

## 🚦 Getting Started

### 1. Prerequisites
- Python 3.10+
- Node.js & npm

### 2. Backend Setup
1. `cd backend`
2. `pip install pathway fastapi uvicorn requests python-dotenv`
3. `python main.py` (This starts Ingestion, Pipeline, and API simultaneously)

### 3. Frontend Setup
1. `cd frontend`
2. `npm install`
3. `npm start`

### 4. Credentials
- Demo User: `admin@verdex.ai`
- Demo Password: `password`

## 📊 Pages Included
- **Dashboard**: Real-time environmental health.
- **Optimization**: AI-driven sustainability tips.
- **ESG Report**: Auto-generated disclosure summary.
- **AI Chatbot**: Intelligent RAG-based assistant.
- **Carbon Estimation**: Live impact calculator.
- **Settings**: System configuration.
