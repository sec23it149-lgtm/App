-- Task Manager Database Schema
-- PostgreSQL setup for Task Manager application

-- Create database (if not exists - handled by Replit)
-- CREATE DATABASE IF NOT EXISTS taskmanager;

-- Create tasks table
CREATE TABLE IF NOT EXISTS tasks (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    status VARCHAR(20) NOT NULL DEFAULT 'pending' CHECK (status IN ('pending', 'completed')),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create index on status for better performance
CREATE INDEX IF NOT EXISTS idx_tasks_status ON tasks(status);

-- Sample data (optional)
INSERT INTO tasks (title, description, status) VALUES 
    ('Welcome Task', 'This is your first task in the Task Manager!', 'pending'),
    ('Sample Completed Task', 'This shows what a completed task looks like.', 'completed')
ON CONFLICT DO NOTHING;