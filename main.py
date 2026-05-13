"""
Oxie Discord Bot - Main Entry Point
A modern Discord bot with slash commands, anime GIFs, and moderation features.
"""

import os
import sys
import asyncio
import logging
from pathlib import Path
from typing import Optional

import discord
from discord import Intents, Activity, ActivityType
from discord.ext import commands
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(name)s: %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger('Oxie')


class OxieBot(commands.Bot):
    """
    Custom Bot class for Oxie with additional functionality.
    """
    
    def __init__(self) -> None:
        """
        Initialize the bot with intents and command prefix.
        """
        # Define intents - required for modern discord.py
        intents = Intents.default()
        intents.message_content = True
        intents.members = True
        intents.presences = True
        
        # Initialize the bot
        super().__init__(
            command_prefix=commands.when_mentioned_or('!'),
            intents=intents,
            help_command=None,  # We'll use a custom help command
            activity=Activity(
                type=ActivityType.watching,
                name="cute anime moments"
            )
        )
        
        self.owner_id: Optional[int] = None
    
    async def setup_hook(self) -> None:
        """
        Called when the bot is starting up.
        Load all cogs from the cogs directory.
        """
        logger.info("Loading cogs...")
        
        # Get the cogs directory
        cogs_dir = Path(__file__).parent / "cogs"
        
        # Load all Python files from cogs directory
        if cogs_dir.exists():
            for cog_file in cogs_dir.glob("*.py"):
                if cog_file.name != "__init__.py":
                    try:
                        await self.load_extension(f"cogs.{cog_file.stem}")
                        logger.info(f"Loaded cog: {cog_file.stem}")
                    except Exception as e:
                        logger.error(f"Failed to load cog {cog_file.stem}: {e}")
        else:
            logger.warning("Cogs directory not found!")
    
    async def on_ready(self) -> None:
        """
        Called when the bot is fully logged in and ready.
        """
        logger.info("=" * 50)
        logger.info(f"Logged in as: {self.user.name}")
        logger.info(f"Bot ID: {self.user.id}")
        logger.info(f"Discord.py version: {discord.__version__}")
        logger.info(f"Connected to {len(self.guilds)} guilds")
        logger.info("=" * 50)
        logger.info("Oxie is online! 🎉")
        
        # Sync slash commands with Discord
        try:
            logger.info("Syncing slash commands...")
            synced = await self.tree.sync()
            logger.info(f"Synced {len(synced)} slash commands!")
        except Exception as e:
            logger.error(f"Failed to sync commands: {e}")
    
    async def on_guild_join(self, guild: discord.Guild) -> None:
        """
        Called when the bot joins a new guild.
        """
        logger.info(f"Joined new guild: {guild.name} (ID: {guild.id})")
    
    async def on_guild_remove(self, guild: discord.Guild) -> None:
        """
        Called when the bot leaves a guild.
        """
        logger.info(f"Left guild: {guild.name} (ID: {guild.id})")
    
    async def on_command_error(self, ctx: commands.Context, error: Exception) -> None:
        """
        Global error handler for command errors.
        """
        if isinstance(error, commands.CommandNotFound):
            return  # Ignore unknown commands
        
        if isinstance(error, commands.MissingRequiredArgument):
            await ctx.send("❌ You're missing a required argument!")
            return
        
        if isinstance(error, commands.BadArgument):
            await ctx.send("❌ Invalid argument provided!")
            return
        
        if isinstance(error, commands.MissingPermissions):
            await ctx.send("❌ You don't have permission to use this command!")
            return
        
        if isinstance(error, commands.CommandOnCooldown):
            await ctx.send(f"⏱️ This command is on cooldown! Try again in {error.retry_after:.1f}s")
            return
        
        # Log unexpected errors
        logger.error(f"Command error: {error}", exc_info=True)
        await ctx.send("❌ An unexpected error occurred!")


def main() -> None:
    """
    Main function to run the bot.
    """
    # Get the bot token from environment variables
    token = os.getenv("DISCORD_TOKEN")
    
    if not token:
        logger.error("DISCORD_TOKEN not found in environment variables!")
        logger.error("Please add your bot token to the .env file")
        sys.exit(1)
    
    # Create and run the bot
    bot = OxieBot()
    
    try:
        logger.info("Starting Oxie bot...")
        asyncio.run(bot.start(token))
    except KeyboardInterrupt:
        logger.info("Bot stopped by user")
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
