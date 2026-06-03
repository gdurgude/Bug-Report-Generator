# Auto Bug Report Generator 🐛

A developer tool that automatically analyzes Python tracebacks and generates perfectly formatted GitHub issues — saving developers time writing bug reports.

## The Problem
Writing good bug reports is time consuming. Developers often skip important details like affected files, steps to reproduce, and suggested fixes. This tool does it all automatically.

## Features
- 🔍 Automatically analyzes Python tracebacks
- 📁 Identifies affected files and line numbers
- 🔄 Generates steps to reproduce
- 💡 Suggests fixes based on error type
- 🎯 Severity scoring (High / Medium / Low)
- 📋 One click GitHub issue creation

## Tech Stack
![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat&logo=fastapi&logoColor=white)
![GitHub API](https://img.shields.io/badge/GitHub_API-181717?style=flat&logo=github&logoColor=white)

## How to Run
1. Clone the repo
2. Create a virtual environment: `python -m venv venv`
3. Activate it: `venv\Scripts\activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Add your GitHub token to `.env`
6. Run: `uvicorn main:app --reload`
7. Open `http://127.0.0.1:8000`

## How to Use
1. Paste any Python traceback into the text box
2. Click **Analyze Bug** to get instant analysis
3. Optionally enter a repo name and click **Create GitHub Issue**