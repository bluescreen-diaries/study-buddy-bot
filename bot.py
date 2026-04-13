import discord
from discord.ext import commands
import anthropic
import os
from dotenv import load_dotenv
from apscheduler.schedulers.asyncio import AsyncIOScheduler
import asyncio

# Load environment variables
load_dotenv()
DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
DISCORD_CHANNEL_ID = int(os.getenv("DISCORD_CHANNEL_ID"))

# Load system prompt
with open("system_prompt.txt", "r") as f:
    SYSTEM_PROMPT = f.read()

# Set up Discord bot
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

# Set up Anthropic client
client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

# Ask Claude something
def ask_claude(prompt):
    message = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": prompt}]
    )
    return message.content[0].text

# Split long messages for Discord's 2000 char limit
async def send_long(ctx, text):
    if len(text) <= 2000:
        await ctx.send(text)
    else:
        chunks = [text[i:i+1900] for i in range(0, len(text), 1900)]
        for chunk in chunks:
            await ctx.send(chunk)

# Bot is ready
@bot.event
async def on_ready():
    print(f"StudyBuddy is online as {bot.user}")
    scheduler.start()

# Explain command
@bot.command(name="explain")
async def explain(ctx, *, topic):
    await ctx.send(f"🔍 Looking up **{topic}**...")
    response = ask_claude(f"Explain this concept to me in plain English: {topic}")
    await send_long(ctx, response)

# Quiz command
@bot.command(name="quiz")
async def quiz(ctx, *, topic="networking"):
    await ctx.send(f"🧠 Generating a question about **{topic}**...")
    response = ask_claude(
        f"Ask me one quiz question about {topic}. "
        f"Just ask the question — don't give the answer yet. "
        f"Match the difficulty to an entry-level sysadmin/IT role. "
        f"End with 'Reply with your answer and I'll grade it!'"
    )
    await send_long(ctx, response)

# Grade answer command
@bot.command(name="answer")
async def answer(ctx, *, user_answer):
    await ctx.send("📝 Grading your answer...")
    response = ask_claude(
        f"The student just answered a quiz question with: '{user_answer}'. "
        f"Grade their answer — tell them if they're right or wrong, "
        f"explain why, and add one extra insight they should know. "
        f"Keep it concise and encouraging but honest."
    )
    await send_long(ctx, response)

# Python lesson command
@bot.command(name="python")
async def python_lesson(ctx, *, level="beginner"):
    await ctx.send(f"🐍 Fetching your **{level}** Python lesson for today...")
    response = ask_claude(
        f"Give me one small Python concept or technique I can learn today at {level} level. "
        f"Keep it tied to sysadmin, IT, networking, or security context — not generic examples. "
        f"Include a short code snippet and explain what it does line by line. "
        f"Keep it approachable and practical."
    )
    await send_long(ctx, response)

# Scenario command
@bot.command(name="scenario")
async def scenario(ctx):
    await ctx.send("🖥️ Setting up your scenario...")
    response = ask_claude(
        "Drop me into a sysadmin or networking troubleshooting scenario. "
        "You are the system — describe what's wrong without giving away the answer. "
        "Give me just enough info to start diagnosing. "
        "End with 'What do you check first?'"
    )
    await send_long(ctx, response)

# Daily curiosity post
async def post_curiosity():
    channel = bot.get_channel(DISCORD_CHANNEL_ID)
    if channel:
        fact = ask_claude(
            "Give me one surprising, genuinely interesting Curiosity of the Day. "
            "Pick randomly from: networking, sysadmin, bash, Python, cybersecurity, "
            "virtualization, or AI. Keep it short and Discord-friendly. "
            "Start with an emoji and a bold title."
        )
        await channel.send(f"📚 **Curiosity of the Day**\n\n{fact}")

# Scheduler
scheduler = AsyncIOScheduler()
scheduler.add_job(post_curiosity, "cron", hour=9, minute=0)

# Run the bot
bot.run(DISCORD_TOKEN)