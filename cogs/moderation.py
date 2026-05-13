"""
Moderation Commands Cog - Server Moderation Tools
Contains moderation slash commands like clear, timeout, kick, and ban.
"""

import discord
from discord import app_commands
from discord.ext import commands
from datetime import timedelta, datetime


class Moderation(commands.Cog):
    """
    Moderation commands for server management.
    """
    
    def __init__(self, bot: commands.Bot) -> None:
        """
        Initialize the Moderation cog.
        """
        self.bot = bot
    
    @app_commands.command(name="clear", description="🧹 Clear messages from the channel")
    @app_commands.describe(amount="Number of messages to clear (1-100)")
    @app_commands.checks.has_permissions(manage_messages=True)
    @app_commands.checks.bot_has_permissions(manage_messages=True)
    @app_commands.cooldown(rate=1, per=5.0)
    async def clear(
        self,
        interaction: discord.Interaction,
        amount: app_commands.Range[int, 1, 100]
    ) -> None:
        """
        Clear a specified number of messages from the channel.
        """
        # Defer the response as we need to delete messages
        await interaction.response.defer()
        
        try:
            # Delete messages
            deleted = await interaction.channel.purge(limit=amount)
            
            # Create confirmation embed
            embed = discord.Embed(
                title="🧹 Messages Cleared",
                description=f"Successfully deleted **{len(deleted)}** message(s)",
                color=discord.Color.green()
            )
            embed.set_footer(text=f"Moderator: {interaction.user.name}")
            embed.timestamp = discord.utils.utcnow()
            
            # Send confirmation message
            await interaction.followup.send(embed=embed, delete_after=5)
            
        except Exception as e:
            # Send error message
            embed = discord.Embed(
                title="❌ Error",
                description=f"Failed to clear messages: {str(e)}",
                color=discord.Color.red()
            )
            await interaction.followup.send(embed=embed, ephemeral=True)
    
    @app_commands.command(name="timeout", description="⏰ Timeout a user")
    @app_commands.describe(
        user="The user to timeout",
        duration="Duration in minutes (1-10080)",
        reason="Reason for the timeout"
    )
    @app_commands.checks.has_permissions(moderate_members=True)
    @app_commands.checks.bot_has_permissions(moderate_members=True)
    @app_commands.cooldown(rate=1, per=10.0)
    async def timeout(
        self,
        interaction: discord.Interaction,
        user: discord.Member,
        duration: app_commands.Range[int, 1, 10080],
        reason: str = "No reason provided"
    ) -> None:
        """
        Timeout a user for a specified duration.
        """
        # Check if user can be timed out
        if user.top_role >= interaction.user.top_role and interaction.user.id != interaction.guild.owner_id:
            await interaction.response.send_message(
                "❌ You cannot timeout someone with equal or higher role!",
                ephemeral=True
            )
            return
        
        if user.top_role >= interaction.guild.me.top_role:
            await interaction.response.send_message(
                "❌ I cannot timeout someone with equal or higher role than me!",
                ephemeral=True
            )
            return
        
        try:
            # Calculate timeout end time
            timeout_end = discord.utils.utcnow() + timedelta(minutes=duration)
            
            # Timeout the user
            await user.timeout(until=timeout_end, reason=reason)
            
            # Create success embed
            embed = discord.Embed(
                title="⏰ User Timed Out",
                color=discord.Color.orange()
            )
            embed.add_field(name="User", value=f"{user.mention} (`{user.id}`)", inline=False)
            embed.add_field(name="Duration", value=f"{duration} minutes", inline=True)
            embed.add_field(name="Reason", value=reason, inline=True)
            embed.add_field(name="Timeout Ends", value=timeout_end.strftime("%B %d, %Y at %H:%M UTC"), inline=False)
            embed.set_footer(text=f"Moderator: {interaction.user.name}")
            embed.timestamp = discord.utils.utcnow()
            
            await interaction.response.send_message(embed=embed)
            
        except Exception as e:
            embed = discord.Embed(
                title="❌ Error",
                description=f"Failed to timeout user: {str(e)}",
                color=discord.Color.red()
            )
            await interaction.response.send_message(embed=embed, ephemeral=True)
    
    @app_commands.command(name="kick", description="👢 Kick a user from the server")
    @app_commands.describe(
        user="The user to kick",
        reason="Reason for the kick"
    )
    @app_commands.checks.has_permissions(kick_members=True)
    @app_commands.checks.bot_has_permissions(kick_members=True)
    @app_commands.cooldown(rate=1, per=10.0)
    async def kick(
        self,
        interaction: discord.Interaction,
        user: discord.Member,
        reason: str = "No reason provided"
    ) -> None:
        """
        Kick a user from the server.
        """
        # Check if user can be kicked
        if user.top_role >= interaction.user.top_role and interaction.user.id != interaction.guild.owner_id:
            await interaction.response.send_message(
                "❌ You cannot kick someone with equal or higher role!",
                ephemeral=True
            )
            return
        
        if user.top_role >= interaction.guild.me.top_role:
            await interaction.response.send_message(
                "❌ I cannot kick someone with equal or higher role than me!",
                ephemeral=True
            )
            return
        
        try:
            # Kick the user
            await user.kick(reason=reason)
            
            # Create success embed
            embed = discord.Embed(
                title="👢 User Kicked",
                color=discord.Color.red()
            )
            embed.add_field(name="User", value=f"{user.mention} (`{user.id}`)", inline=False)
            embed.add_field(name="Reason", value=reason, inline=True)
            embed.set_footer(text=f"Moderator: {interaction.user.name}")
            embed.timestamp = discord.utils.utcnow()
            
            await interaction.response.send_message(embed=embed)
            
        except Exception as e:
            embed = discord.Embed(
                title="❌ Error",
                description=f"Failed to kick user: {str(e)}",
                color=discord.Color.red()
            )
            await interaction.response.send_message(embed=embed, ephemeral=True)
    
    @app_commands.command(name="ban", description="🔨 Ban a user from the server")
    @app_commands.describe(
        user="The user to ban",
        reason="Reason for the ban",
        delete_message_days="Delete messages from past days (0-7)"
    )
    @app_commands.checks.has_permissions(ban_members=True)
    @app_commands.checks.bot_has_permissions(ban_members=True)
    @app_commands.cooldown(rate=1, per=10.0)
    async def ban(
        self,
        interaction: discord.Interaction,
        user: discord.Member,
        reason: str = "No reason provided",
        delete_message_days: app_commands.Range[int, 0, 7] = 0
    ) -> None:
        """
        Ban a user from the server.
        """
        # Check if user can be banned
        if user.top_role >= interaction.user.top_role and interaction.user.id != interaction.guild.owner_id:
            await interaction.response.send_message(
                "❌ You cannot ban someone with equal or higher role!",
                ephemeral=True
            )
            return
        
        if user.top_role >= interaction.guild.me.top_role:
            await interaction.response.send_message(
                "❌ I cannot ban someone with equal or higher role than me!",
                ephemeral=True
            )
            return
        
        try:
            # Ban the user
            await user.ban(reason=reason, delete_message_days=delete_message_days)
            
            # Create success embed
            embed = discord.Embed(
                title="🔨 User Banned",
                color=discord.Color.dark_red()
            )
            embed.add_field(name="User", value=f"{user.mention} (`{user.id}`)", inline=False)
            embed.add_field(name="Reason", value=reason, inline=True)
            embed.add_field(name="Messages Deleted", value=f"Last {delete_message_days} days", inline=True)
            embed.set_footer(text=f"Moderator: {interaction.user.name}")
            embed.timestamp = discord.utils.utcnow()
            
            await interaction.response.send_message(embed=embed)
            
        except Exception as e:
            embed = discord.Embed(
                title="❌ Error",
                description=f"Failed to ban user: {str(e)}",
                color=discord.Color.red()
            )
            await interaction.response.send_message(embed=embed, ephemeral=True)
    
    @clear.error
    @timeout.error
    @kick.error
    @ban.error
    async def moderation_error(
        self,
        interaction: discord.Interaction,
        error: app_commands.AppCommandError
    ) -> None:
        """
        Error handler for moderation commands.
        """
        if isinstance(error, app_commands.MissingPermissions):
            await interaction.response.send_message(
                "❌ You don't have permission to use this command!",
                ephemeral=True
            )
        elif isinstance(error, app_commands.BotMissingPermissions):
            await interaction.response.send_message(
                "❌ I don't have the required permissions to perform this action!",
                ephemeral=True
            )
        elif isinstance(error, app_commands.CommandOnCooldown):
            await interaction.response.send_message(
                f"⏱️ This command is on cooldown! Try again in {error.retry_after:.1f}s",
                ephemeral=True
            )
        else:
            await interaction.response.send_message(
                f"❌ An error occurred: {str(error)}",
                ephemeral=True
            )


async def setup(bot: commands.Bot) -> None:
    """
    Setup function to load the cog.
    """
    await bot.add_cog(Moderation(bot))
