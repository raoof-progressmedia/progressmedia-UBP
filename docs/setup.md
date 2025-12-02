
# 🌍 Universal Boilerplate — Setup Guide
> Stack: Next.js + Tailwind CSS + Spring Boot + FastAPI + Tauri
> Goal: One codebase for web, desktop, and AI-powered apps

## Overview
This boilerplate provides a unified foundation for modern, cross-platform apps.

## Folder structure
```
universal-boilerplate/
├── frontend/        → Next.js + Tailwind
├── backend/         → Spring Boot backend
├── ai/              → Python FastAPI (AI)
├── desktop/         → Tauri (desktop wrapper)
├── database/        → SQL schema + Docker setup
└── docs/            → Documentation
```

## Prerequisites
Node.js, npm/yarn, Java (17+), Maven, Python 3.10+, Docker (optional), Git.

## Quick start (development)
# Start backend (Spring Boot)
cd backend && mvn spring-boot:run

# Start AI service (FastAPI)
cd ai && python -m venv venv && source venv/bin/activate && pip install -r requirements.txt && uvicorn main:app --reload

# Run frontend (Next.js)
cd frontend && npm install && npm run dev

# Run desktop (Tauri)
cd desktop && npm install && npm run tauri dev

Frontend → http://localhost:3000
Backend → http://localhost:8080
AI API → http://localhost:8000 (if using uvicorn default)
