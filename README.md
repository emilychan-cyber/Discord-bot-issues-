# Discord Bot Setup Guide

This is a comprehensive Discord bot built with Python using the discord.py library. The bot includes various fun and utility commands.

## Features

### 🎮 Fun Commands
- `!hello` - Bot greets you
- `!ping` - Check bot latency
- `!roll [sides]` - Roll a dice (default 6 sides)
- `!flip` - Flip a coin
- `!8ball <question>` - Ask the magic 8-ball
- `!remind <seconds> <message>` - Set a reminder

### 📊 Utility Commands
- `!info` - Display bot information
- `!userinfo [@user]` - Get user information
- `!serverinfo` - Get server information
- `!poll <question> <option1> <option2> ...` - Create a poll
- `!clear [amount]` - Clear messages (requires permissions)

### 🌤️ Other Features
- Welcome messages for new members
- Error handling
- Embedded messages for better appearance

## Setup Instructions

### Step 1: Create a Discord Application

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Click "New Application"
3. Give your application a name
4. Go to the "Bot" section in the left sidebar
5. Click "Add Bot"
6. Copy the bot token (keep this secret!)

### Step 2: Set Bot Permissions

1. In the Discord Developer Portal, go to "OAuth2" > "URL Generator"
2. Select "bot" in Scopes
3. Select these permissions in Bot Permissions:
   - Send Messages
   - Read Message History
   - Use Slash Commands
   - Manage Messages (for clear command)
   - Add Reactions
   - Embed Links
   - Attach Files
   - Read Messages/View Channels

### Step 3: Install Dependencies

```bash
# Navigate to the bot directory
cd C:\Users\ADMIN\CascadeProjects\discord-bot

# Install required packages
pip install -r requirements.txt
```

### Step 4: Configure Bot Token

1. Copy `.env.example` to `.env`:
   ```bash
   copy .env.example .env
   ```

2. Edit the `.env` file and replace `your_bot_token_here` with your actual bot token:
   ```
   DISCORD_BOT_TOKEN=your_actual_bot_token_here
   ```

### Step 5: Invite Bot to Your Server

1. Use the OAuth2 URL you generated in Step 2
2. Select your server and authorize the bot
3. The bot will appear in your server (offline until you run it)

### Step 6: Run the Bot

```bash
python bot.py
```

If successful, you should see:
```
[Bot Name] has connected to Discord!
Bot is in 1 servers
```

## Adding the Bot to Your Server

### Method 1: Using OAuth2 URL Generator (Recommended)

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Select your application
3. Go to "OAuth2" > "URL Generator"
4. Select "bot" scope
5. Select required permissions:
   - **Essential Permissions:**
     - Send Messages
     - Read Message History
     - Use External Emojis
     - Add Reactions
     - Embed Links
   
   - **Optional Permissions (for advanced features):**
     - Manage Messages (for !clear command)
     - Kick Members (if you add moderation)
     - Ban Members (if you add moderation)

6. Copy the generated URL
7. Open the URL in your browser
8. Select your server and click "Authorize"

### Method 2: Manual Invite Link

Replace `YOUR_CLIENT_ID` with your bot's Client ID:
```
https://discord.com/api/oauth2/authorize?client_id=YOUR_CLIENT_ID&permissions=8&scope=bot
```

## Bot Commands Usage

### Basic Commands
```
!hello                          # Bot says hello
!ping                          # Check bot latency
!info                          # Bot information
```

### Fun Commands
```
!roll                          # Roll a 6-sided dice
!roll 20                       # Roll a 20-sided dice
!flip                          # Flip a coin
!8ball Will I pass my exam?    # Ask magic 8-ball
!remind 60 Check the oven      # Remind in 60 seconds
```

### Utility Commands
```
!userinfo                      # Your info
!userinfo @username            # Someone else's info
!serverinfo                    # Server information
!poll "Favorite color?" Red Blue Green  # Create a poll
!clear 10                      # Delete 10 messages (needs permissions)
```

## Troubleshooting

### Common Issues

1. **Bot appears offline**
   - Check if the bot token is correct in `.env`
   - Make sure you're running `python bot.py`
   - Check console for error messages

2. **Commands not working**
   - Make sure the bot has "Send Messages" permission
   - Check if you're using the correct prefix (`!`)
   - Ensure the bot can see the channel

3. **Permission errors**
   - Make sure the bot has required permissions in the server
   - Check role hierarchy (bot role should be above roles it needs to manage)

4. **Import errors**
   - Run `pip install -r requirements.txt`
   - Make sure you're using Python 3.8 or higher

### Getting Help

- Check the console output for error messages
- Make sure all dependencies are installed
- Verify your bot token is correct
- Ensure the bot has proper permissions in your Discord server

## Customization

You can easily customize the bot by:

1. **Adding new commands** - Add new `@bot.command()` functions
2. **Changing the prefix** - Modify the `command_prefix` in the Bot initialization
3. **Adding more features** - Integrate APIs, databases, or other services
4. **Modifying responses** - Change the embed colors, messages, or reactions

## Security Notes

- **Never share your bot token publicly**
- Keep your `.env` file private (it's in .gitignore)
- Use environment variables for sensitive data
- Regularly regenerate your bot token if compromised

## Next Steps

Consider adding these features:
- Music playback
- Moderation commands
- Database integration
- Web dashboard
- Slash commands
- Weather API integration
- Custom server settings

Enjoy your Discord bot! 🤖
