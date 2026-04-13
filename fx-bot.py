import anthropic
import discord
import os
from dotenv import load_dotenv

# Load keys from environment .env
load_dotenv()
CLAUDE_KEY = os.getenv('CLAUDE-TOKEN')
DISCORD_KEY = os.getenv('DISCORD-TOKEN')

# Initialize Claude API client
claude_client = anthropic.Anthropic(api_key=CLAUDE_KEY)

def call_claude(question, mode='pirate'):
    message = claude_client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        messages=[
            {
                "role": "user", 
                 "content": f"Respond like a {mode} to the following question: {question}"
            }
        ]
    )

    # Print the response
    response = message.content[0].text
    return response

# Initialize Discord connection
intents = discord.Intents.default()
intents.message_content = True  
discord_client = discord.Client(intents=intents)

@discord_client.event
async def on_ready():
    print(f'LOG: We have logged in as {discord_client.user}')

@discord_client.event
async def on_message(message):
    if message.author == discord_client.user:
        return
    
    content = message.content.lower()

    # Respond to $hello
    if content.startswith('$hello'):
        print(f"LOG Message: {content}")     
        await message.channel.send('Hello back to you!') 

    # Respond to $question
    if content.startswith('$question'):
        print(f"LOG Message: {content}")       
        message_content = content.split("$question")[1]
        print(f"LOG Question: {message_content}")

        response = call_claude(message_content)   
        print(f"LOG Assistant response: {response}")

        await message.channel.send(response)
    
    # Respond to $news
    if content.startswith('$news'):
        print(f"LOG Message: {content}")       
        message_content = content.split("$news")[1]
        print(f"LOG Question: {message_content}")

        response = call_claude(message_content, 'newscaster')   
        print(f"LOG Assistant response: {response}")

        await message.channel.send(response)

# Run bot code
discord_client.run(DISCORD_KEY)