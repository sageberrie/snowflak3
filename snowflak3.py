import asyncio
import discord
from datetime import datetime, timezone
import os

TOKEN = os.getenv("DISCORD_TOKEN")

async def main():
    user_id = int(input("Discord User ID: "))

    intents = discord.Intents.none()
    client = discord.Client(intents=intents)

    @client.event
    async def on_ready():
        try:
            user = await client.fetch_user(user_id)

            created = user.created_at
            now = datetime.now(timezone.utc)

            age_days = (now - created).days

            print("\nDiscord Account Information")
            print("-" * 40)
            print(f"Username    : {user.name}")
            print(f"Display Name: {user.display_name}")
            print(f"User ID     : {user.id}")
            print(f"Created     : {created:%Y-%m-%d %H:%M:%S UTC}")
            print(f"Age (days)  : {age_days}")
            print("-" * 40)

        except Exception as e:
            print(f"Error: {e}")

        await client.close()

    await client.start(TOKEN)

asyncio.run(main())
