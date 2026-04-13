# 🤖 StudyBuddy Bot

A personal Discord bot that helps me study for sysadmin, networking, and IT roles. 
Built with Python and powered by the Anthropic Claude API.

> ⚠️ This project was built collaboratively with Claude (Anthropic) as part of my 
> IT portfolio. The architecture, logic, and learning are mine — Claude assisted 
> with code structure and debugging.

## Features

- `!explain <topic>` — explains any IT, networking, or sysadmin concept in plain English
- `!quiz <topic>` — generates a quiz question on any topic
- `!answer <your answer>` — grades your answer and adds extra context
- `!python [level]` — daily Python micro-lesson tied to sysadmin/IT context
- `!scenario` — drops you into a live troubleshooting simulation
- 📬 Daily Curiosity of the Day — auto-posts every morning at 9am

## Tech Stack

- Python 3.14
- discord.py
- Anthropic Claude API
- APScheduler
- SQLite (coming soon)
- python-dotenv

## Status

🚧 In progress — SQLite score tracking and `!progress` command coming next

## Setup

1. Clone the repo
2. Create a virtual environment and install dependencies: