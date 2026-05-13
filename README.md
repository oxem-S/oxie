# 🎀 Oxie Discord Bot

A modern, cute Discord bot with anime reaction GIFs, slash commands, and moderation features.

## ✨ Features

- **15 Fun Commands** with anime reaction GIFs (kiss, hug, slap, pat, cuddle, bite, punch, highfive, tickle, feed, stare, dance, blush, wave, sleep)
- **Utility Commands** (ping, userinfo, avatar, serverinfo, help)
- **Moderation Commands** (clear, timeout, kick, ban) with permission checks
- **Modern Slash Commands** using discord.py 2.0
- **Beautiful Embeds** with colors, timestamps, and footers
- **Cooldown System** to prevent spam
- **Error Handling** and logging
- **Clean Cog Structure** for easy maintenance

## 📁 Project Structure

```
bot/
│
├── cogs/
│   ├── fun.py          # Fun commands with GIFs
│   ├── moderation.py   # Moderation commands
│   └── utility.py      # Utility commands
│
├── assets/
│   └── gifs.json       # Anime GIF URLs organized by action
│
├── .env                # Bot token (not in git)
├── requirements.txt    # Python dependencies
├── main.py            # Main bot entry point
└── README.md          # This file
```

## 🚀 Installation

### Prerequisites

- Python 3.10 or higher
- A Discord Bot Token (get one from [Discord Developer Portal](https://discord.com/developers/applications))

### Step 1: Install Dependencies

Open your terminal/command prompt in the project directory and run:

```bash
pip install -r requirements.txt
```

This will install:
- `discord.py==2.3.2` - The Discord library
- `python-dotenv==1.0.0` - For loading environment variables

### Step 2: Configure the Bot Token

1. Open the `.env` file in a text editor
2. Replace `your_bot_token_here` with your actual Discord bot token

```env
DISCORD_TOKEN=your_actual_bot_token_here
```

**Important:** Never share your bot token or commit it to public repositories!

### Step 3: Enable Required Intents

1. Go to the [Discord Developer Portal](https://discord.com/developers/applications)
2. Select your application
3. Go to the "Bot" tab
4. Enable the following intents:
   - **Message Content Intent** - Required for commands
   - **Server Members Intent** - Required for userinfo
   - **Presence Intent** - Required for status checking
5. Save changes

### Step 4: Invite the Bot to Your Server

1. In the Discord Developer Portal, go to the "OAuth2" tab
2. Under "URL Generator", select the following scopes:
   - `bot`
   - `applications.commands`
3. Under "Bot Permissions", select:
   - **General**: View Channels, Send Messages, Embed Links, Read Message History
   - **Moderation**: Manage Messages, Moderate Members, Kick Members, Ban Members
4. Copy the generated URL and open it in your browser
5. Select your server and authorize the bot

## ▶️ Starting the Bot

### Method 1: Direct Run

```bash
python main.py
```

### Method 2: Using Python Module

```bash
python -m main
```

The bot will start and you should see:

```
2024-01-01 12:00:00 [INFO] Oxie: Loading cogs...
2024-01-01 12:00:00 [INFO] Oxie: Loaded cog: fun
2024-01-01 12:00:00 [INFO] Oxie: Loaded cog: utility
2024-01-01 12:00:00 [INFO] Oxie: Loaded cog: moderation
2024-01-01 12:00:00 [INFO] Oxie: Starting Oxie bot...
==================================================
2024-01-01 12:00:01 [INFO] Oxie: Logged in as: Oxie
2024-01-01 12:00:01 [INFO] Oxie: Bot ID: 123456789012345678
2024-01-01 12:00:01 [INFO] Oxie: Discord.py version: 2.3.2
2024-01-01 12:00:01 [INFO] Oxie: Connected to 1 guilds
==================================================
2024-01-01 12:00:01 [INFO] Oxie: Oxie is online! 🎉
2024-01-01 12:00:02 [INFO] Oxie: Synced 19 slash commands!
```

## 🖼️ Adding GIFs

The bot uses `assets/gifs.json` to store GIF URLs organized by action. Each command has its own category of GIFs.

### How to Add GIFs

1. Open `assets/gifs.json`
2. Find the action you want to add GIFs to (e.g., "kiss", "hug")
3. Add new GIF URLs to the array

Example:
```json
{
  "kiss": [
    "https://media.giphy.com/media/EXAMPLE1/giphy.gif",
    "https://media.giphy.com/media/EXAMPLE2/giphy.gif",
    "https://media.giphy.com/media/EXAMPLE3/giphy.gif"
  ]
}
```

### Where to Find Anime GIFs

- [Giphy](https://giphy.com) - Search for "anime kiss", "anime hug", etc.
- [Tenor](https://tenor.com) - Great for reaction GIFs
- [Pinterest] - Search for anime reaction GIFs

### Important GIF Guidelines

- Use **high-quality** GIFs that load quickly
- Ensure GIFs are **anime style** and thematically appropriate
- **No NSFW content** - keep it family-friendly
- Test URLs to ensure they work and aren't broken
- Add 3-5 GIFs per action for variety

### Adding a New Action

To add a new fun command with GIFs:

1. Add the GIF URLs to `gifs.json`:
```json
{
  "wink": [
    "https://media.giphy.com/media/EXAMPLE/giphy.gif"
  ]
}
```

2. Add the command in `cogs/fun.py`:
```python
@app_commands.command(name="wink", description="😉 Wink at someone!")
@app_commands.describe(user="The user to wink at")
@app_commands.cooldown(rate=1, per=3.0)
async def wink(
    self,
    interaction: discord.Interaction,
    user: discord.Member
) -> None:
    if user == interaction.user:
        await interaction.response.send_message(
            "❌ You can't wink at yourself!",
            ephemeral=True
        )
        return
    
    embed = self._create_action_embed(
        user1=interaction.user,
        user2=user,
        action="wink",
        title="😉 Wink",
        description="**{user1}** winked at **{user2}** 😉",
        color=discord.Color.from_rgb(255, 182, 193)
    )
    
    await interaction.response.send_message(embed=embed)
```

3. Restart the bot to sync the new command

## 🔧 Creating New Commands

### Adding a New Utility Command

1. Open `cogs/utility.py`
2. Add your command using the `@app_commands.command` decorator

Example:
```python
@app_commands.command(name="hello", description="👋 Say hello!")
@app_commands.cooldown(rate=1, per=3.0)
async def hello(self, interaction: discord.Interaction) -> None:
    embed = discord.Embed(
        title="👋 Hello!",
        description=f"Hello {interaction.user.mention}!",
        color=discord.Color.green()
    )
    embed.set_footer(text=f"Requested by {interaction.user.name}")
    embed.timestamp = discord.utils.utcnow()
    
    await interaction.response.send_message(embed=embed)
```

### Adding a New Moderation Command

1. Open `cogs/moderation.py`
2. Add permission checks using `@app_commands.checks`

Example:
```python
@app_commands.command(name="mute", description="🔇 Mute a user")
@app_commands.describe(user="The user to mute", reason="Reason for mute")
@app_commands.checks.has_permissions(moderate_members=True)
@app_commands.checks.bot_has_permissions(moderate_members=True)
async def mute(
    self,
    interaction: discord.Interaction,
    user: discord.Member,
    reason: str = "No reason provided"
) -> None:
    # Your mute logic here
    pass
```

### Creating a New Cog

1. Create a new file in `cogs/` (e.g., `cogs/music.py`)
2. Use this template:

```python
import discord
from discord import app_commands
from discord.ext import commands

class Music(commands.Cog):
    """Music commands."""
    
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot
    
    @app_commands.command(name="play", description="🎵 Play a song")
    async def play(self, interaction: discord.Interaction, query: str) -> None:
        await interaction.response.send_message(f"Playing: {query}")

async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(Music(bot))
```

3. The bot will automatically load it on startup

## 🌐 Hosting the Bot

### Option 1: Local Hosting (For Testing)

Run the bot on your local machine:
```bash
python main.py
```

**Note:** The bot will go offline when you close the terminal.

### Option 2: Using a VPS (Recommended for Production)

Popular VPS providers:
- [DigitalOcean](https://www.digitalocean.com) - $5/month
- [Linode](https://www.linode.com) - $5/month
- [Vultr](https://www.vultr.com) - $5/month
- [Hetzner](https://www.hetzner.com) - €4/month

**Steps:**
1. Create a VPS account and deploy a server (Ubuntu 22.04 recommended)
2. SSH into your server
3. Install Python: `sudo apt update && sudo apt install python3 python3-pip`
4. Upload your bot files (using SCP or Git)
5. Install dependencies: `pip3 install -r requirements.txt`
6. Run the bot: `python3 main.py`

**To keep it running 24/7, use PM2:**
```bash
sudo npm install -g pm2
pm2 start main.py --name oxie-bot
pm2 save
pm2 startup
```

### Option 3: Using Docker

Create a `Dockerfile`:
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "main.py"]
```

Build and run:
```bash
docker build -t oxie-bot .
docker run -d --name oxie-bot --restart unless-stopped oxie-bot
```

### Option 4: Cloud Hosting Services

- [Heroku](https://www.heroku.com) - Free tier available
- [Railway](https://railway.app) - Easy deployment
- [Render](https://render.com) - Free tier available
- [Replit](https://replit.com) - Free for small projects

## 📋 Available Commands

### Fun Commands
- `/kiss @user` - Kiss someone 💋
- `/hug @user` - Give a warm hug 🤗
- `/slap @user` - Slap someone 💢
- `/pat @user` - Pat someone's head 🫳
- `/cuddle @user` - Cuddle with someone ❤️
- `/bite @user` - Bite someone 🦷
- `/punch @user` - Punch someone 👊
- `/highfive @user` - High-five someone ✋
- `/tickle @user` - Tickle someone 😆
- `/feed @user` - Feed someone 🍖
- `/stare @user` - Stare at someone 👀
- `/dance @user` - Dance with someone 💃
- `/blush @user` - Blush at someone 😳
- `/wave @user` - Wave at someone 👋
- `/sleep` - Go to sleep 😴

### Utility Commands
- `/ping` - Check bot latency 🏓
- `/userinfo [@user]` - Get user information 👤
- `/avatar [@user]` - Get user's avatar 🖼️
- `/serverinfo` - Get server information 🏛️
- `/help` - Show all commands 📚

### Moderation Commands
- `/clear [amount]` - Clear messages (Requires Manage Messages) 🧹
- `/timeout @user [duration] [reason]` - Timeout a user (Requires Moderate Members) ⏰
- `/kick @user [reason]` - Kick a user (Requires Kick Members) 👢
- `/ban @user [reason]` - Ban a user (Requires Ban Members) 🔨

## 🛠️ Troubleshooting

### Bot won't start
- Check that your token is correct in `.env`
- Ensure all dependencies are installed
- Check that Python version is 3.10+

### Commands not showing up
- Wait a few minutes after starting the bot (slash commands take time to sync)
- Check that "Message Content Intent" is enabled in Discord Developer Portal
- Try restarting the bot

### GIFs not loading
- Check that GIF URLs in `gifs.json` are valid
- Ensure URLs are publicly accessible
- Check your internet connection

### Permission errors
- Ensure bot has required permissions in the server
- Check that role hierarchy is correct (bot role should be above users for moderation)

## 📝 License

This project is open source and available for personal use.

## 💡 Tips

- Use `/help` to see all available commands
- Most commands have cooldowns to prevent spam
- Hover over commands in Discord for more information
- Customize the bot's status in `main.py` (line 52)
- Add your own GIFs to make the bot unique!

## 🤝 Support

If you encounter issues or need help:
1. Check the troubleshooting section above
2. Review the Discord.py documentation: https://discordpy.readthedocs.io/
3. Check the logs in your terminal for error messages

---

Made with ❤️ using discord.py 2.0
