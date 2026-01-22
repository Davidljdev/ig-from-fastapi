# IG Automation Pipeline

This repository contains an end-to-end automation workflow built with Python, FastAPI, and GitHub Actions. The project is designed as a modular system where each subproject has a clear responsibility within the overall data and validation pipeline.

The main goal is to demonstrate backend integration, automation, and SDET-oriented practices such as scheduled execution, API validation, logging, and CI orchestration.

## Project Structure

This repository is organized into multiple subprojects:

- **downloader/**  
  A Python project responsible for downloading Instagram videos using Instaloader and a FastAPI-based backend. It retrieves pending URLs from the API, processes them, and updates their status after execution.

- **api-validator/** *(planned / in progress)*  
  A validation and testing project focused on automated API checks after the downloader finishes. It ensures data consistency (for example, that no pending URLs remain) and validates the system behavior end to end.

- **fastapi-backend/** *(separate repository)*  
  The FastAPI service that exposes APIs and connects to the database. This service runs independently (for example, on Render) and is consumed by the automation projects.

## GitHub Actions

GitHub Actions is used to orchestrate the workflow:
- Scheduled executions (cron-based)
- Sequential job execution (downloader → validator)
- Secure secrets handling
- Execution logs and status reporting

## How to Explore This Repository

Each subproject contains its own `README.md` with detailed setup instructions, dependencies, and execution steps.

👉 Please navigate into each folder to understand its purpose and implementation details.

## Purpose

This repository is intended as a portfolio project to showcase automation design, CI/CD practices, backend interaction, and test validation strategies commonly used in SDET and backend engineering roles.
