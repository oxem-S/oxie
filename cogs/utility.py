"""
Utility Commands Cog - Bot Information and User Commands
Contains utility slash commands like ping, userinfo, avatar, serverinfo, and help.
"""

import asyncio
import re
import discord
from discord import app_commands
from discord.ext import commands


class Utility(commands.Cog):
    """
    Utility commands for bot information and user data.
    """
    
    def __init__(self, bot: commands.Bot) -> None:
        """
        Initialize the Utility cog.
        """
        self.bot = bot
        
        # List of inappropriate words to filter (can be expanded)
        self.inappropriate_words = [
            # Racial slurs and variations
            "nigger", "nigga", "nga", "n1gga", "n1gger", "nigg",
            "faggot", "fag", "f4g", "f4ggot",
            
            # Hate speech
            "hitler", "nazi", "nzi", "naz1", "kys", "kill yourself",
            
            # Sexual content and slurs
            "rape", "grape", "r4pe", "rap3",
            "porn", "p0rn", "pr0n", "nsfw",
            "sex", "sx", "s3x", "secks",
            "pussy", "possy", "pussi", "puss", "pusy", "puzzy",
            "dick", "d1ck", "dik", "dic",
            "cock", "cck", "c0ck", "cok", "coc",
            "cum", "cvm", "cvmshot",
            
            # Profanity
            "fuck", "fck", "fuk", "f4ck", "f4k", "fuuck", "fuuuck",
            "shit", "sh1t", "shlt", "sht", "sh!t",
            "bitch", "b1tch", "b!tch", "btch", "biatch",
            "cunt", "cunt", "kunnt", "kunt",
            "ass", "a$$", "azz", "ars",
            "damn", "dam", "d4mn",
            "hell", "h3ll",
            
            # Mental health slurs
            "retard", "retarded", "retard", "ret4rd", "r3tard", "ret", "rtard",
            "spastic", "spaz",
            
            # Gender slurs
            "whore", "wh0re", "hore", "hoar",
            "slut", "slvt", "s1ut", "hoe", "ho", "thot",
            
            # Other inappropriate terms
            "incest", "inc3st",
            "pedophile", "ped0", "p3do",
            "suicide", "su1cide",
            "terrorist", "terror",
            "murder", "murda",
            "kill", "k1ll",
            "death", "d3ath",
            
            # Drug references
            "cocaine", "coke", "heroin", "meth",
            
            # Violent terms
            "massacre", "genocide", "holocaust"
        ]
    
    def _is_inappropriate(self, nickname: str) -> bool:
        """
        Check if a nickname contains inappropriate content.
        
        Args:
            nickname: The nickname to check.
            
        Returns:
            bool: True if inappropriate, False otherwise.
        """
        nickname_lower = nickname.lower()
        
        # Check for exact matches
        for word in self.inappropriate_words:
            if word in nickname_lower:
                return True
        
        # Check for common bypass attempts (leetspeak, spaces, special chars)
        # Remove common special characters and spaces
        cleaned = re.sub(r'[^a-zA-Z0-9]', '', nickname_lower)
        for word in self.inappropriate_words:
            if word in cleaned:
                return True
        
        # Check for number substitutions (leetspeak)
        # Replace common number substitutions with letters
        leet_replacements = {
            '0': 'o', '1': 'i', '1': 'l', '2': 'z', '3': 'e', '4': 'a',
            '5': 's', '6': 'g', '7': 't', '8': 'b', '9': 'g'
        }
        leet_cleaned = cleaned
        for num, letter in leet_replacements.items():
            leet_cleaned = leet_cleaned.replace(num, letter)
        
        for word in self.inappropriate_words:
            if word in leet_cleaned:
                return True
        
        # Check for repeated characters (e.g., fffuuuccckk)
        # Remove repeated characters
        deduped = ''.join(char for i, char in enumerate(cleaned) if i == 0 or char != cleaned[i-1])
        for word in self.inappropriate_words:
            if word in deduped:
                return True
        
        # Check for character insertion between letters (e.g., f.u.c.k)
        # Remove all non-alphanumeric characters
        no_special = re.sub(r'[^a-zA-Z0-9]', '', nickname_lower)
        for word in self.inappropriate_words:
            if word in no_special:
                return True
        
        # Check for reversed words (e.g., kcuf for fuck)
        reversed_nickname = cleaned[::-1]
        for word in self.inappropriate_words:
            if word in reversed_nickname:
                return True
        
        # Check for partial matches (catches abbreviations)
        # If nickname is very short (3-4 chars), check if it's a known abbreviation
        if len(cleaned) <= 4:
            for word in self.inappropriate_words:
                # Check if the short nickname is contained in any inappropriate word
                if cleaned in word and len(cleaned) >= 2:
                    return True
        
        return False
    
    @app_commands.command(name="ping", description="🏓 Check the bot's latency")
    @app_commands.cooldown(rate=1, per=5.0)
    async def ping(self, interaction: discord.Interaction) -> None:
        """
        Check the bot's latency to Discord servers.
        """
        # Calculate latency in milliseconds
        latency_ms = round(self.bot.latency * 1000)
        
        # Determine color based on latency
        if latency_ms < 100:
            color = discord.Color.green()
            status = "Excellent"
        elif latency_ms < 200:
            color = discord.Color.yellow()
            status = "Good"
        elif latency_ms < 500:
            color = discord.Color.orange()
            status = "Fair"
        else:
            color = discord.Color.red()
            status = "Poor"
        
        # Create embed
        embed = discord.Embed(
            title="🏓 Pong!",
            description=f"**Latency:** {latency_ms}ms\n**Status:** {status}",
            color=color
        )
        embed.set_footer(text=f"Requested by {interaction.user.name}")
        embed.timestamp = discord.utils.utcnow()
        
        await interaction.response.send_message(embed=embed)
    
    @app_commands.command(name="userinfo", description="👤 Get information about a user")
    @app_commands.describe(user="The user to get info about (defaults to yourself)")
    @app_commands.cooldown(rate=1, per=5.0)
    async def userinfo(
        self,
        interaction: discord.Interaction,
        user: discord.Member = None
    ) -> None:
        """
        Get detailed information about a user.
        """
        # Use the command user if no user specified
        target = user or interaction.user
        
        # Calculate account age
        account_age = (discord.utils.utcnow() - target.created_at).days
        
        # Calculate join date (if in a guild)
        if isinstance(target, discord.Member):
            join_age = (discord.utils.utcnow() - target.joined_at).days if target.joined_at else 0
            join_date = target.joined_at.strftime("%B %d, %Y") if target.joined_at else "N/A"
        else:
            join_age = 0
            join_date = "N/A"
        
        # Get top role
        top_role = target.top_role.name if isinstance(target, discord.Member) else "N/A"
        top_role_color = target.top_role.color if isinstance(target, discord.Member) else discord.Color.blue()
        
        # Check if user is a bot
        is_bot = "Yes" if target.bot else "No"
        
        # Create embed
        embed = discord.Embed(
            title=f"👤 User Info: {target.name}",
            color=top_role_color
        )
        
        # Add user avatar
        embed.set_thumbnail(url=target.display_avatar.url)
        
        # Add fields
        embed.add_field(name="Username", value=f"{target.name}#{target.discriminator}", inline=True)
        embed.add_field(name="Display Name", value=target.display_name, inline=True)
        embed.add_field(name="User ID", value=f"`{target.id}`", inline=True)
        embed.add_field(name="Is Bot?", value=is_bot, inline=True)
        embed.add_field(name="Account Created", value=target.created_at.strftime("%B %d, %Y"), inline=True)
        embed.add_field(name="Account Age", value=f"{account_age} days", inline=True)
        
        if isinstance(target, discord.Member):
            embed.add_field(name="Joined Server", value=join_date, inline=True)
            embed.add_field(name="Server Join Age", value=f"{join_age} days", inline=True)
            embed.add_field(name="Top Role", value=top_role, inline=True)
            embed.add_field(name="Roles", value=f"{len(target.roles)} roles", inline=True)
        
        embed.set_footer(text=f"Requested by {interaction.user.name}")
        embed.timestamp = discord.utils.utcnow()
        
        await interaction.response.send_message(embed=embed)
    
    @app_commands.command(name="avatar", description="🖼️ Get a user's avatar")
    @app_commands.describe(user="The user to get avatar from (defaults to yourself)")
    @app_commands.cooldown(rate=1, per=3.0)
    async def avatar(
        self,
        interaction: discord.Interaction,
        user: discord.Member = None
    ) -> None:
        """
        Get a user's avatar in full size.
        """
        # Use the command user if no user specified
        target = user or interaction.user
        
        # Get avatar URLs
        avatar_url = target.display_avatar.url
        
        # Create embed
        embed = discord.Embed(
            title=f"🖼️ {target.name}'s Avatar",
            color=discord.Color.blue()
        )
        embed.set_image(url=avatar_url)
        embed.add_field(name="Download", value=f"[Click here]({avatar_url})", inline=False)
        embed.set_footer(text=f"Requested by {interaction.user.name}")
        embed.timestamp = discord.utils.utcnow()
        
        await interaction.response.send_message(embed=embed)
    
    @app_commands.command(name="serverinfo", description="🏛️ Get information about the server")
    @app_commands.cooldown(rate=1, per=10.0)
    async def serverinfo(self, interaction: discord.Interaction) -> None:
        """
        Get detailed information about the current server.
        """
        guild = interaction.guild
        
        if not guild:
            await interaction.response.send_message(
                "❌ This command can only be used in a server!",
                ephemeral=True
            )
            return
        
        # Count members by status
        online = sum(1 for m in guild.members if m.status != discord.Status.offline)
        offline = len(guild.members) - online
        
        # Count bots
        bots = sum(1 for m in guild.members if m.bot)
        humans = len(guild.members) - bots
        
        # Get channel counts
        text_channels = len(guild.text_channels)
        voice_channels = len(guild.voice_channels)
        
        # Get server age
        server_age = (discord.utils.utcnow() - guild.created_at).days
        
        # Get verification level
        verification_levels = {
            discord.VerificationLevel.none: "None",
            discord.VerificationLevel.low: "Low",
            discord.VerificationLevel.medium: "Medium",
            discord.VerificationLevel.high: "High",
            discord.VerificationLevel.highest: "Highest"
        }
        verification = verification_levels.get(guild.verification_level, "Unknown")
        
        # Create embed
        embed = discord.Embed(
            title=f"🏛️ Server Info: {guild.name}",
            description=f"{guild.description or 'No description'}",
            color=discord.Color.gold()
        )
        
        # Add server icon if available
        if guild.icon:
            embed.set_thumbnail(url=guild.icon.url)
        
        # Add fields
        embed.add_field(name="Server ID", value=f"`{guild.id}`", inline=True)
        embed.add_field(name="Owner", value=guild.owner.mention if guild.owner else "Unknown", inline=True)
        embed.add_field(name="Created", value=guild.created_at.strftime("%B %d, %Y"), inline=True)
        embed.add_field(name="Server Age", value=f"{server_age} days", inline=True)
        embed.add_field(name="Verification Level", value=verification, inline=True)
        embed.add_field(name="Members", value=f"{len(guild.members)} total", inline=True)
        embed.add_field(name="🟢 Online", value=online, inline=True)
        embed.add_field(name="⚫ Offline", value=offline, inline=True)
        embed.add_field(name="👤 Humans", value=humans, inline=True)
        embed.add_field(name="🤖 Bots", value=bots, inline=True)
        embed.add_field(name="💬 Text Channels", value=text_channels, inline=True)
        embed.add_field(name="🔊 Voice Channels", value=voice_channels, inline=True)
        embed.add_field(name="📁 Roles", value=len(guild.roles), inline=True)
        
        embed.set_footer(text=f"Requested by {interaction.user.name}")
        embed.timestamp = discord.utils.utcnow()
        
        await interaction.response.send_message(embed=embed)
    
    @app_commands.command(name="nickname", description="🏷️ Change someone's nickname for 20 seconds!")
    @app_commands.describe(
        user="The user whose nickname to change",
        nickname="The new nickname (max 32 characters)"
    )
    @app_commands.cooldown(rate=1, per=3600.0)  # 1 hour cooldown
    async def nickname(
        self,
        interaction: discord.Interaction,
        user: discord.Member,
        nickname: app_commands.Range[str, 1, 32]
    ) -> None:
        """
        Change a user's nickname temporarily for 20 seconds.
        """
        # Check if in a guild
        if not interaction.guild:
            await interaction.response.send_message(
                "❌ This command can only be used in a server!",
                ephemeral=True
            )
            return
        
        # Check if user is trying to change themselves
        if user == interaction.user:
            await interaction.response.send_message(
                "❌ You can't change your own nickname with this command!",
                ephemeral=True
            )
            return
        
        # Check if trying to change a bot
        if user.bot:
            await interaction.response.send_message(
                "❌ You can't change a bot's nickname!",
                ephemeral=True
            )
            return
        
        # Check if trying to change server owner
        if user == interaction.guild.owner:
            await interaction.response.send_message(
                "❌ You can't change the server owner's nickname!",
                ephemeral=True
            )
            return
        
        # Check for inappropriate content
        if self._is_inappropriate(nickname):
            await interaction.response.send_message(
                "❌ That nickname contains inappropriate content!",
                ephemeral=True
            )
            return
        
        # Check if bot has permission to change nicknames
        if not interaction.guild.me.guild_permissions.change_nicknames:
            await interaction.response.send_message(
                "❌ I don't have permission to change nicknames!",
                ephemeral=True
            )
            return
        
        # Check role hierarchy
        if user.top_role >= interaction.guild.me.top_role:
            await interaction.response.send_message(
                "❌ I cannot change the nickname of someone with equal or higher role than me!",
                ephemeral=True
            )
            return
        
        # Store the original nickname
        original_nickname = user.nick or user.name
        
        try:
            # Change the nickname
            await user.edit(nick=nickname)
            
            # Create success embed
            embed = discord.Embed(
                title="🏷️ Nickname Changed!",
                description=f"Changed **{user.mention}**'s nickname to **{nickname}**",
                color=discord.Color.from_rgb(255, 182, 193)
            )
            embed.add_field(name="⏱️ Duration", value="20 seconds", inline=True)
            embed.add_field(name="🔄 Original", value=original_nickname, inline=True)
            embed.add_field(
                name="⚠️ Note",
                value="The nickname will automatically revert after 20 seconds",
                inline=False
            )
            embed.set_footer(text=f"Requested by {interaction.user.name}")
            embed.timestamp = discord.utils.utcnow()
            
            await interaction.response.send_message(embed=embed)
            
            # Wait 20 seconds then revert the nickname
            await asyncio.sleep(20)
            
            # Try to revert the nickname
            try:
                await user.edit(nick=original_nickname)
                
                # Send revert notification
                revert_embed = discord.Embed(
                    title="🔄 Nickname Reverted",
                    description=f"**{user.mention}**'s nickname has been reverted to **{original_nickname}**",
                    color=discord.Color.from_rgb(173, 216, 230)
                )
                revert_embed.set_footer(text="Auto-revert after 20 seconds")
                revert_embed.timestamp = discord.utils.utcnow()
                
                await interaction.followup.send(embed=revert_embed)
                
            except Exception as revert_error:
                # If revert fails, log it but don't error out
                print(f"Failed to revert nickname for {user.name}: {revert_error}")
                
        except Exception as e:
            embed = discord.Embed(
                title="❌ Error",
                description=f"Failed to change nickname: {str(e)}",
                color=discord.Color.red()
            )
            await interaction.response.send_message(embed=embed, ephemeral=True)
    
    @app_commands.command(name="help", description="📚 Show all available commands")
    @app_commands.cooldown(rate=1, per=10.0)
    async def help(self, interaction: discord.Interaction) -> None:
        """
        Display a help menu with all available commands.
        """
        # Create main help embed
        embed = discord.Embed(
            title="📚 Oxie's Help Menu",
            description="A cute Discord bot with anime reaction GIFs!",
            color=discord.Color.from_rgb(147, 112, 219)
        )
        
        embed.set_thumbnail(url=self.bot.user.display_avatar.url if self.bot.user else None)
        
        # Fun commands section
        fun_commands = """
**💝 Fun Commands**
`/kiss` - Kiss someone 💋
`/hug` - Give a warm hug 🤗
`/slap` - Slap someone 💢
`/pat` - Pat someone's head 🫳
`/cuddle` - Cuddle with someone ❤️
`/bite` - Bite someone 🦷
`/punch` - Punch someone 👊
`/highfive` - High-five someone ✋
`/tickle` - Tickle someone 😆
`/feed` - Feed someone 🍖
`/stare` - Stare at someone 👀
`/dance` - Dance with someone 💃
`/blush` - Blush at someone 😳
`/wave` - Wave at someone 👋
`/sleep` - Go to sleep 😴
"""
        
        # Utility commands section
        utility_commands = """
**🔧 Utility Commands**
`/ping` - Check bot latency 🏓
`/userinfo` - Get user information 👤
`/avatar` - Get user's avatar 🖼️
`/serverinfo` - Get server information 🏛️
`/nickname` - Change someone's nickname for 20s (1h cooldown) 🏷️
"""
        
        # Moderation commands section
        moderation_commands = """
**🛡️ Moderation Commands**
`/clear` - Clear messages (Requires Manage Messages)
`/timeout` - Timeout a user (Requires Moderate Members)
`/kick` - Kick a user (Requires Kick Members)
`/ban` - Ban a user (Requires Ban Members)
"""
        
        # Add fields to embed
        embed.add_field(name="Fun", value=fun_commands, inline=False)
        embed.add_field(name="Utility", value=utility_commands, inline=False)
        embed.add_field(name="Moderation", value=moderation_commands, inline=False)
        
        embed.add_field(
            name="💡 Tips",
            value="• Use `/` to see all commands\n• Most commands have cooldowns to prevent spam\n• Hover over commands for more info",
            inline=False
        )
        
        embed.set_footer(text=f"Requested by {interaction.user.name} | Total Commands: 20")
        embed.timestamp = discord.utils.utcnow()
        
        await interaction.response.send_message(embed=embed)


async def setup(bot: commands.Bot) -> None:
    """
    Setup function to load the cog.
    """
    await bot.add_cog(Utility(bot))
