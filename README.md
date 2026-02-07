# Internal Operations Workflow Application

## Overview
A backend system to manage internal operational requests with role-based access
and controlled workflow transitions.

## Features
- User roles: Requester, Reviewer, Executor, Observer
- Workflow lifecycle with validations
- Role-based authorization
- Versioning and audit safety
- REST APIs with FastAPI

## Tech Stack
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic

## Run Instructions
pip install -r requirements.txt
uvicorn main:app --reload

Open: http://127.0.0.1:8000/docs