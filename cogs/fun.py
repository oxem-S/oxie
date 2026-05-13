"""
Fun Commands Cog - Anime Reaction GIFs
Contains all fun slash commands with anime GIFs.
"""

import json
import random
from pathlib import Path
from typing import Optional

import discord
from discord import app_commands
from discord.ext import commands


class Fun(commands.Cog):
    """
    Fun commands with anime reaction GIFs.
    """
    
    def __init__(self, bot: commands.Bot) -> None:
        """
        Initialize the Fun cog.
        """
        self.bot = bot
        self.gifs_data = self._load_gifs()
    
    def _load_gifs(self) -> dict:
        """
        Load GIF URLs from the JSON file.
        
        Returns:
            dict: Dictionary containing GIF URLs organized by action.
        """
        try:
            gifs_path = Path(__file__).parent.parent / "assets" / "gifs.json"
            with open(gifs_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            print("Warning: gifs.json not found!")
            return {}
        except json.JSONDecodeError:
            print("Warning: Invalid JSON in gifs.json!")
            return {}
    
    def _get_random_gif(self, action: str) -> Optional[str]:
        """
        Get a random GIF URL for a specific action.
        
        Args:
            action: The action name (e.g., 'kiss', 'hug').
            
        Returns:
            Optional[str]: A random GIF URL or None if no GIFs available.
        """
        gifs = self.gifs_data.get(action, [])
        if not gifs:
            return None
        return random.choice(gifs)
    
    def _create_action_embed(
        self,
        user1: discord.Member,
        user2: discord.Member,
        action: str,
        title: str,
        description: str,
        color: discord.Color
    ) -> discord.Embed:
        """
        Create a standardized embed for action commands.
        
        Args:
            user1: The user performing the action.
            user2: The user receiving the action.
            action: The action name for GIF selection.
            title: The embed title.
            description: The embed description with placeholders.
            color: The embed color.
            
        Returns:
            discord.Embed: The created embed.
        """
        # Get a random GIF
        gif_url = self._get_random_gif(action)
        
        # Create the embed
        embed = discord.Embed(
            title=title,
            description=description.format(
                user1=user1.mention,
                user2=user2.mention
            ),
            color=color
        )
        
        # Add GIF if available
        if gif_url:
            embed.set_image(url=gif_url)
        else:
            embed.set_footer(text="No GIF available for this action 😢")
        
        # Add timestamp
        embed.timestamp = discord.utils.utcnow()
        
        return embed
    
    @app_commands.command(name="kiss", description="💋 Kiss someone!")
    @app_commands.describe(user="The user to kiss")
    @app_commands.cooldown(rate=1, per=3.0)
    async def kiss(
        self,
        interaction: discord.Interaction,
        user: discord.Member
    ) -> None:
        """
        Kiss another user with a cute anime GIF.
        """
        if user == interaction.user:
            await interaction.response.send_message(
                "❌ You can't kiss yourself!",
                ephemeral=True
            )
            return
        
        embed = self._create_action_embed(
            user1=interaction.user,
            user2=user,
            action="kiss",
            title="💋 Kiss",
            description="**{user1}** kissed **{user2}** 💖",
            color=discord.Color.pink()
        )
        
        await interaction.response.send_message(embed=embed)
    
    @app_commands.command(name="hug", description="🤗 Give someone a warm hug!")
    @app_commands.describe(user="The user to hug")
    @app_commands.cooldown(rate=1, per=3.0)
    async def hug(
        self,
        interaction: discord.Interaction,
        user: discord.Member
    ) -> None:
        """
        Hug another user with a cute anime GIF.
        """
        if user == interaction.user:
            await interaction.response.send_message(
                "❌ You can't hug yourself!",
                ephemeral=True
            )
            return
        
        embed = self._create_action_embed(
            user1=interaction.user,
            user2=user,
            action="hug",
            title="🤗 Hug",
            description="**{user1}** gave **{user2}** a warm hug 🤗",
            color=discord.Color.from_rgb(255, 182, 193)
        )
        
        await interaction.response.send_message(embed=embed)
    
    @app_commands.command(name="slap", description="💢 Slap someone!")
    @app_commands.describe(user="The user to slap")
    @app_commands.cooldown(rate=1, per=5.0)
    async def slap(
        self,
        interaction: discord.Interaction,
        user: discord.Member
    ) -> None:
        """
        Slap another user with an anime GIF.
        """
        if user == interaction.user:
            await interaction.response.send_message(
                "❌ You can't slap yourself!",
                ephemeral=True
            )
            return
        
        embed = self._create_action_embed(
            user1=interaction.user,
            user2=user,
            action="slap",
            title="💢 Slap",
            description="**{user1}** slapped **{user2}** 💢",
            color=discord.Color.red()
        )
        
        await interaction.response.send_message(embed=embed)
    
    @app_commands.command(name="pat", description="🫳 Pat someone's head!")
    @app_commands.describe(user="The user to pat")
    @app_commands.cooldown(rate=1, per=3.0)
    async def pat(
        self,
        interaction: discord.Interaction,
        user: discord.Member
    ) -> None:
        """
        Pat another user's head with a cute anime GIF.
        """
        if user == interaction.user:
            await interaction.response.send_message(
                "❌ You can't pat yourself!",
                ephemeral=True
            )
            return
        
        embed = self._create_action_embed(
            user1=interaction.user,
            user2=user,
            action="pat",
            title="🫳 Headpat",
            description="**{user1}** pats **{user2}**'s head 🫳",
            color=discord.Color.from_rgb(255, 218, 185)
        )
        
        await interaction.response.send_message(embed=embed)
    
    @app_commands.command(name="cuddle", description="❤️ Cuddle with someone!")
    @app_commands.describe(user="The user to cuddle with")
    @app_commands.cooldown(rate=1, per=5.0)
    async def cuddle(
        self,
        interaction: discord.Interaction,
        user: discord.Member
    ) -> None:
        """
        Cuddle with another user using an anime GIF.
        """
        if user == interaction.user:
            await interaction.response.send_message(
                "❌ You can't cuddle yourself!",
                ephemeral=True
            )
            return
        
        embed = self._create_action_embed(
            user1=interaction.user,
            user2=user,
            action="cuddle",
            title="❤️ Cuddle",
            description="**{user1}** cuddles with **{user2}** ❤️",
            color=discord.Color.from_rgb(255, 105, 180)
        )
        
        await interaction.response.send_message(embed=embed)
    
    @app_commands.command(name="bite", description="🦷 Bite someone!")
    @app_commands.describe(user="The user to bite")
    @app_commands.cooldown(rate=1, per=5.0)
    async def bite(
        self,
        interaction: discord.Interaction,
        user: discord.Member
    ) -> None:
        """
        Bite another user with an anime GIF.
        """
        if user == interaction.user:
            await interaction.response.send_message(
                "❌ You can't bite yourself!",
                ephemeral=True
            )
            return
        
        embed = self._create_action_embed(
            user1=interaction.user,
            user2=user,
            action="bite",
            title="🦷 Bite",
            description="**{user1}** bit **{user2}** 🦷",
            color=discord.Color.from_rgb(255, 140, 0)
        )
        
        await interaction.response.send_message(embed=embed)
    
    @app_commands.command(name="punch", description="👊 Punch someone!")
    @app_commands.describe(user="The user to punch")
    @app_commands.cooldown(rate=1, per=5.0)
    async def punch(
        self,
        interaction: discord.Interaction,
        user: discord.Member
    ) -> None:
        """
        Punch another user with an anime GIF.
        """
        if user == interaction.user:
            await interaction.response.send_message(
                "❌ You can't punch yourself!",
                ephemeral=True
            )
            return
        
        embed = self._create_action_embed(
            user1=interaction.user,
            user2=user,
            action="punch",
            title="👊 Punch",
            description="**{user1}** punched **{user2}** 👊",
            color=discord.Color.dark_red()
        )
        
        await interaction.response.send_message(embed=embed)
    
    @app_commands.command(name="highfive", description="✋ High-five someone!")
    @app_commands.describe(user="The user to high-five")
    @app_commands.cooldown(rate=1, per=3.0)
    async def highfive(
        self,
        interaction: discord.Interaction,
        user: discord.Member
    ) -> None:
        """
        High-five another user with an anime GIF.
        """
        if user == interaction.user:
            await interaction.response.send_message(
                "❌ You can't high-five yourself!",
                ephemeral=True
            )
            return
        
        embed = self._create_action_embed(
            user1=interaction.user,
            user2=user,
            action="highfive",
            title="✋ High-Five",
            description="**{user1}** high-fived **{user2}** ✋",
            color=discord.Color.gold()
        )
        
        await interaction.response.send_message(embed=embed)
    
    @app_commands.command(name="tickle", description="😆 Tickle someone!")
    @app_commands.describe(user="The user to tickle")
    @app_commands.cooldown(rate=1, per=3.0)
    async def tickle(
        self,
        interaction: discord.Interaction,
        user: discord.Member
    ) -> None:
        """
        Tickle another user with an anime GIF.
        """
        if user == interaction.user:
            await interaction.response.send_message(
                "❌ You can't tickle yourself!",
                ephemeral=True
            )
            return
        
        embed = self._create_action_embed(
            user1=interaction.user,
            user2=user,
            action="tickle",
            title="😆 Tickle",
            description="**{user1}** tickled **{user2}** 😆",
            color=discord.Color.from_rgb(255, 255, 0)
        )
        
        await interaction.response.send_message(embed=embed)
    
    @app_commands.command(name="feed", description="🍖 Feed someone!")
    @app_commands.describe(user="The user to feed")
    @app_commands.cooldown(rate=1, per=3.0)
    async def feed(
        self,
        interaction: discord.Interaction,
        user: discord.Member
    ) -> None:
        """
        Feed another user with an anime GIF.
        """
        if user == interaction.user:
            await interaction.response.send_message(
                "❌ You can't feed yourself!",
                ephemeral=True
            )
            return
        
        embed = self._create_action_embed(
            user1=interaction.user,
            user2=user,
            action="feed",
            title="🍖 Feed",
            description="**{user1}** fed **{user2}** 🍖",
            color=discord.Color.from_rgb(139, 69, 19)
        )
        
        await interaction.response.send_message(embed=embed)
    
    @app_commands.command(name="stare", description="👀 Stare at someone!")
    @app_commands.describe(user="The user to stare at")
    @app_commands.cooldown(rate=1, per=3.0)
    async def stare(
        self,
        interaction: discord.Interaction,
        user: discord.Member
    ) -> None:
        """
        Stare at another user with an anime GIF.
        """
        if user == interaction.user:
            await interaction.response.send_message(
                "❌ You can't stare at yourself!",
                ephemeral=True
            )
            return
        
        embed = self._create_action_embed(
            user1=interaction.user,
            user2=user,
            action="stare",
            title="👀 Stare",
            description="**{user1}** is staring at **{user2}** 👀",
            color=discord.Color.purple()
        )
        
        await interaction.response.send_message(embed=embed)
    
    @app_commands.command(name="dance", description="💃 Dance with someone!")
    @app_commands.describe(user="The user to dance with")
    @app_commands.cooldown(rate=1, per=5.0)
    async def dance(
        self,
        interaction: discord.Interaction,
        user: discord.Member
    ) -> None:
        """
        Dance with another user using an anime GIF.
        """
        if user == interaction.user:
            await interaction.response.send_message(
                "❌ You can't dance with yourself!",
                ephemeral=True
            )
            return
        
        embed = self._create_action_embed(
            user1=interaction.user,
            user2=user,
            action="dance",
            title="💃 Dance",
            description="**{user1}** is dancing with **{user2}** 💃",
            color=discord.Color.magenta()
        )
        
        await interaction.response.send_message(embed=embed)
    
    @app_commands.command(name="blush", description="😳 Blush at someone!")
    @app_commands.describe(user="The user to blush at")
    @app_commands.cooldown(rate=1, per=3.0)
    async def blush(
        self,
        interaction: discord.Interaction,
        user: discord.Member
    ) -> None:
        """
        Blush at another user with an anime GIF.
        """
        if user == interaction.user:
            await interaction.response.send_message(
                "❌ You can't blush at yourself!",
                ephemeral=True
            )
            return
        
        embed = self._create_action_embed(
            user1=interaction.user,
            user2=user,
            action="blush",
            title="😳 Blush",
            description="**{user1}** is blushing at **{user2}** 😳",
            color=discord.Color.from_rgb(255, 192, 203)
        )
        
        await interaction.response.send_message(embed=embed)
    
    @app_commands.command(name="wave", description="👋 Wave at someone!")
    @app_commands.describe(user="The user to wave at")
    @app_commands.cooldown(rate=1, per=3.0)
    async def wave(
        self,
        interaction: discord.Interaction,
        user: discord.Member
    ) -> None:
        """
        Wave at another user with an anime GIF.
        """
        if user == interaction.user:
            await interaction.response.send_message(
                "❌ You can't wave at yourself!",
                ephemeral=True
            )
            return
        
        embed = self._create_action_embed(
            user1=interaction.user,
            user2=user,
            action="wave",
            title="👋 Wave",
            description="**{user1}** waved at **{user2}** 👋",
            color=discord.Color.from_rgb(135, 206, 250)
        )
        
        await interaction.response.send_message(embed=embed)
    
    @app_commands.command(name="sleep", description="😴 Go to sleep!")
    @app_commands.cooldown(rate=1, per=10.0)
    async def sleep(self, interaction: discord.Interaction) -> None:
        """
        Show a sleeping anime GIF.
        """
        gif_url = self._get_random_gif("sleep")
        
        embed = discord.Embed(
            title="😴 Sleep",
            description=f"**{interaction.user.mention}** is going to sleep 😴💤",
            color=discord.Color.from_rgb(100, 149, 237)
        )
        
        if gif_url:
            embed.set_image(url=gif_url)
        else:
            embed.set_footer(text="No GIF available for this action 😢")
        
        embed.timestamp = discord.utils.utcnow()
        
        await interaction.response.send_message(embed=embed)


async def setup(bot: commands.Bot) -> None:
    """
    Setup function to load the cog.
    """
    await bot.add_cog(Fun(bot))
