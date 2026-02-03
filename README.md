# AI Business Co-Pilot

A SaaS platform that helps small and medium-sized businesses make data-driven decisions.

## Project Structure

- `apps/web`: Next.js Frontend
- `apps/api`: FastAPI Backend
- `services/ai-engine`: Python AI/ML Service
- `services/data-sync`: Celery Worker for Data Synchronization

## Getting Started

1. Install dependencies: `npm install`
2. Setup environment variables: `cp .env.example .env`
3. Start development servers: `npm run dev` (requires setting up dev scripts for python services or running them manually as per instructions)
