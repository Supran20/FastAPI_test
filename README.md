# Arcodify Backend Assessment: Auth + Core Microservice (FastAPI)

**Total Time:** 4 hours  
**Tech Stack:** FastAPI, SQLAlchemy, Alembic, PostgreSQL, Redis, gRPC, Celery, Docker

---

## Overview

This project implements a backend microservice for a simple user and posts system with authentication, admin management, caching, background tasks, and gRPC integration. It demonstrates modular architecture and best practices for building production-ready FastAPI applications.

---

## Features

### A) Public “User Side” (~1 hour)

**Endpoints:**
- `POST /api/v1/auth/register` – Register a new user
- `POST /api/v1/auth/login` – Login and issue JWT (access + refresh tokens)
- `GET /api/v1/profile/me` – Retrieve current user profile (JWT protected)
- `GET /api/v1/posts` – Fetch posts with pagination and search (cached in Redis)
- `GET /api/v1/posts/{id}` – Get post details

**Functional Highlights:**
- User registration & login with JWT authentication
- Profile endpoint returning user info
- Posts fetched from an external API, cached in Redis for 60s, supporting search and pagination

---

### B) Admin “Back Office” (~2 hours)

**Endpoints:**
- `GET /api/v1/admin/users` – List users (pagination, search, filter by active/inactive)
- `POST /api/v1/admin/users/{id}/deactivate` – Deactivate a user
- `GET /api/v1/admin/logs` – Fetch last 10 Celery task logs
- gRPC method: `ValidateToken` – Verify JWT and return user ID

**Functional Highlights:**
- Role-based access control (admin vs regular user)
- Admin user management (list/search/deactivate)
- Background task: Send “Welcome Email” asynchronously via Celery (mock implementation)
- gRPC service to validate JWT tokens

---

## Non-Functional Requirements

- **Database:** PostgreSQL with SQLAlchemy ORM and Alembic migrations
- **Caching:** Redis for posts list, with 60s TTL
- **Background Jobs:** Celery + Redis for async email tasks
- **Authentication:** JWT access and refresh tokens
- **Validation:** Pydantic models for request/response
- **Project Structure:** Modular (`routers`, `models`, `schemas`, `services`)
- **Dockerized:** Full Docker Compose setup for app, DB, Redis, and Celery

---

## Project Setup

### 1. Clone Repository
```bash
git clone <your-repo-url>
cd <repo-directory>
