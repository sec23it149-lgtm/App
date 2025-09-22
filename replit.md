# Task Manager Web Application

## Overview

This is a full-stack web application for task management built with Flask and PostgreSQL. The application provides CRUD (Create, Read, Update, Delete) functionality for tasks with a clean, responsive Bootstrap interface. Users can add tasks with titles, descriptions, and status tracking, view all tasks in a card-based layout, edit existing tasks, and delete tasks with confirmation prompts.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Backend Architecture
- **Framework**: Flask web framework with SQLAlchemy ORM for database operations
- **Database Layer**: PostgreSQL with Flask-SQLAlchemy for object-relational mapping
- **Form Handling**: Flask-WTF with WTForms for form validation and CSRF protection
- **Security**: CSRF protection enabled across all forms, environment-based secret key management
- **Database Connection**: Connection pooling with automatic reconnection (pool_recycle: 300s, pool_pre_ping: True)

### Frontend Architecture
- **Template Engine**: Jinja2 templating with template inheritance using a base layout
- **CSS Framework**: Bootstrap 5.1.3 for responsive design and component styling
- **UI Components**: Card-based task display, modal confirmations for deletions, flash messaging system
- **Responsive Design**: Mobile-first approach with Bootstrap grid system

### Data Model
- **Task Entity**: Simple task model with id, title, description, and status fields
- **Status Management**: Enum-based status system (pending/completed) with database constraints
- **Database Schema**: Single table design with primary key auto-increment

### Application Structure
- **MVC Pattern**: Clear separation with models (Task), views (templates), and controllers (Flask routes)
- **Route Organization**: RESTful-style routes for CRUD operations (/, /add, /update/<id>, /delete/<id>)
- **Error Handling**: Flash messaging for user feedback and form validation errors

## External Dependencies

### Core Framework Dependencies
- **Flask 3.1.2**: Web application framework
- **Flask-SQLAlchemy 3.1.1**: Database ORM integration
- **Flask-WTF 1.2.2**: Form handling and CSRF protection
- **WTForms 3.2.1**: Form validation and rendering

### Database
- **PostgreSQL**: Primary database (via DATABASE_URL environment variable)
- **psycopg2-binary 2.9.10**: PostgreSQL adapter for Python

### Frontend Resources
- **Bootstrap 5.1.3**: CSS framework (served via CDN)
- **Custom CSS**: Additional styling in static/style.css for enhanced UI

### Environment Configuration
- **DATABASE_URL**: PostgreSQL connection string (provided by Replit)
- **FLASK_SECRET_KEY**: Session security (production requirement)
- **FLASK_ENV**: Environment detection for development vs production