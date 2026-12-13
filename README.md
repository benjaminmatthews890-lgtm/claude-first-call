# First Claude API Call

My first working integration with the Anthropic API. Built on 6 December 2026 as the real start of my AI engineering journey.

## What it does

A command-line chat loop that takes your question, sends it to Claude through the Anthropic Python SDK, and prints the response. API keys are loaded from a `.env` file (never committed to Git).

## Tech stack

- Python 3.14
- `anthropic` SDK for API calls
- `python-dotenv` for secrets management
- WSL2 / Ubuntu on Windows for the development environment

## Setup

1. Create a `.env` file in the project root:

ANTHROPIC_API_KEY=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 .gitignore
2. Create and activate a virtual environment:
3. Install dependencies:
4. Run:

## What I learned

- Setting up WSL2 and Ubuntu on Windows from scratch
- Python virtual environments and why they matter
- Loading secrets from `.env` files with `python-dotenv`
- Why `.gitignore` is set up before any code gets written
- Making authenticated API calls from Python
- The basic request/response structure of the Anthropic Messages API
- Using VS Code connected to WSL for Linux-native development

## Next

- Convert the script into a Streamlit web app with a browsable URL
- Add proper prompt engineering (system prompts, structured output)
- Extend into a real use case (review response drafter for Sydney hospitality venues)