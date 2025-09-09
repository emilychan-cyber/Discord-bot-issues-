import discord
from discord.ext import commands
import asyncio
import random
import datetime
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Bot configuration
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    """Event triggered when bot is ready"""
    print(f'{bot.user} has connected to Discord!')
    print(f'Bot is in {len(bot.guilds)} servers')
    
    # Set bot status
    await bot.change_presence(
        activity=discord.Game(name="Type !help for commands"),
        status=discord.Status.online
    )

@bot.event
async def on_member_join(member):
    """Welcome new members"""
    channel = discord.utils.get(member.guild.channels, name='general')
    if channel:
        embed = discord.Embed(
            title="Welcome! 🎉",
            description=f"Welcome to the server, {member.mention}!",
            color=0x00ff00
        )
        embed.set_thumbnail(url=member.avatar.url if member.avatar else member.default_avatar.url)
        await channel.send(embed=embed)

@bot.command(name='hello')
async def hello(ctx):
    """Say hello to the bot"""
    await ctx.send(f'Hello {ctx.author.mention}! 👋')

@bot.command(name='ping')
async def ping(ctx):
    """Check bot latency"""
    latency = round(bot.latency * 1000)
    embed = discord.Embed(
        title="🏓 Pong!",
        description=f"Latency: {latency}ms",
        color=0x00ff00
    )
    await ctx.send(embed=embed)

@bot.command(name='info')
async def info(ctx):
    """Display bot information"""
    embed = discord.Embed(
        title="Bot Information",
        color=0x0099ff
    )
    embed.add_field(name="Bot Name", value=bot.user.name, inline=True)
    embed.add_field(name="Servers", value=len(bot.guilds), inline=True)
    embed.add_field(name="Users", value=len(bot.users), inline=True)
    embed.add_field(name="Python Version", value="3.x", inline=True)
    embed.add_field(name="Discord.py Version", value=discord.__version__, inline=True)
    embed.set_thumbnail(url=bot.user.avatar.url if bot.user.avatar else bot.user.default_avatar.url)
    await ctx.send(embed=embed)

@bot.command(name='roll')
async def roll_dice(ctx, sides: int = 6):
    """Roll a dice with specified sides (default 6)"""
    if sides < 2:
        await ctx.send("Dice must have at least 2 sides!")
        return
    
    result = random.randint(1, sides)
    embed = discord.Embed(
        title="🎲 Dice Roll",
        description=f"You rolled a **{result}** on a {sides}-sided dice!",
        color=0xff9900
    )
    await ctx.send(embed=embed)

@bot.command(name='flip')
async def flip_coin(ctx):
    """Flip a coin"""
    result = random.choice(['Heads', 'Tails'])
    embed = discord.Embed(
        title="🪙 Coin Flip",
        description=f"The coin landed on **{result}**!",
        color=0xffff00
    )
    await ctx.send(embed=embed)

@bot.command(name='8ball')
async def eight_ball(ctx, *, question):
    """Ask the magic 8-ball a question"""
    responses = [
        "It is certain", "Reply hazy, try again", "Don't count on it",
        "It is decidedly so", "Ask again later", "My reply is no",
        "Without a doubt", "Better not tell you now", "My sources say no",
        "Yes definitely", "Cannot predict now", "Outlook not so good",
        "You may rely on it", "Concentrate and ask again", "Very doubtful",
        "As I see it, yes", "Most likely", "Outlook good", "Yes",
        "Signs point to yes"
    ]
    
    embed = discord.Embed(
        title="🎱 Magic 8-Ball",
        color=0x800080
    )
    embed.add_field(name="Question", value=question, inline=False)
    embed.add_field(name="Answer", value=random.choice(responses), inline=False)
    await ctx.send(embed=embed)

@bot.command(name='weather')
async def weather(ctx, *, city=None):
    """Get weather information (placeholder - requires API key)"""
    if not city:
        await ctx.send("Please specify a city! Usage: `!weather <city>`")
        return
    
    # This is a placeholder - you would need to integrate with a weather API
    embed = discord.Embed(
        title=f"🌤️ Weather in {city}",
        description="Weather API integration needed. Add your API key to get real weather data!",
        color=0x87CEEB
    )
    await ctx.send(embed=embed)

@bot.command(name='remind')
async def remind_me(ctx, time: int, *, message):
    """Set a reminder (time in seconds)"""
    if time > 86400:  # 24 hours
        await ctx.send("Reminder time cannot exceed 24 hours!")
        return
    
    embed = discord.Embed(
        title="⏰ Reminder Set",
        description=f"I'll remind you in {time} seconds: {message}",
        color=0x00ff00
    )
    await ctx.send(embed=embed)
    
    await asyncio.sleep(time)
    
    reminder_embed = discord.Embed(
        title="⏰ Reminder",
        description=f"{ctx.author.mention}, you asked me to remind you: {message}",
        color=0xff0000
    )
    await ctx.send(embed=reminder_embed)

@bot.command(name='poll')
async def create_poll(ctx, question, *options):
    """Create a poll with reactions"""
    if len(options) < 2:
        await ctx.send("Please provide at least 2 options for the poll!")
        return
    
    if len(options) > 10:
        await ctx.send("Maximum 10 options allowed!")
        return
    
    embed = discord.Embed(
        title="📊 Poll",
        description=question,
        color=0x0099ff
    )
    
    reactions = ['1️⃣', '2️⃣', '3️⃣', '4️⃣', '5️⃣', '6️⃣', '7️⃣', '8️⃣', '9️⃣', '🔟']
    
    for i, option in enumerate(options):
        embed.add_field(name=f"{reactions[i]} Option {i+1}", value=option, inline=False)
    
    poll_message = await ctx.send(embed=embed)
    
    for i in range(len(options)):
        await poll_message.add_reaction(reactions[i])

@bot.command(name='clear')
@commands.has_permissions(manage_messages=True)
async def clear_messages(ctx, amount: int = 5):
    """Clear messages (requires manage_messages permission)"""
    if amount > 100:
        await ctx.send("Cannot delete more than 100 messages at once!")
        return
    
    deleted = await ctx.channel.purge(limit=amount + 1)
    
    embed = discord.Embed(
        title="🗑️ Messages Cleared",
        description=f"Deleted {len(deleted) - 1} messages",
        color=0xff0000
    )
    
    msg = await ctx.send(embed=embed)
    await asyncio.sleep(3)
    await msg.delete()

@bot.command(name='userinfo')
async def user_info(ctx, member: discord.Member = None):
    """Get information about a user"""
    if member is None:
        member = ctx.author
    
    embed = discord.Embed(
        title=f"User Info - {member.display_name}",
        color=member.color
    )
    
    embed.set_thumbnail(url=member.avatar.url if member.avatar else member.default_avatar.url)
    embed.add_field(name="Username", value=f"{member.name}#{member.discriminator}", inline=True)
    embed.add_field(name="ID", value=member.id, inline=True)
    embed.add_field(name="Status", value=str(member.status).title(), inline=True)
    embed.add_field(name="Joined Server", value=member.joined_at.strftime("%Y-%m-%d"), inline=True)
    embed.add_field(name="Account Created", value=member.created_at.strftime("%Y-%m-%d"), inline=True)
    embed.add_field(name="Roles", value=len(member.roles) - 1, inline=True)
    
    await ctx.send(embed=embed)

@bot.command(name='serverinfo')
async def server_info(ctx):
    """Get information about the server"""
    guild = ctx.guild
    
    embed = discord.Embed(
        title=f"Server Info - {guild.name}",
        color=0x0099ff
    )
    
    if guild.icon:
        embed.set_thumbnail(url=guild.icon.url)
    
    embed.add_field(name="Owner", value=guild.owner.mention, inline=True)
    embed.add_field(name="Members", value=guild.member_count, inline=True)
    embed.add_field(name="Channels", value=len(guild.channels), inline=True)
    embed.add_field(name="Roles", value=len(guild.roles), inline=True)
    embed.add_field(name="Created", value=guild.created_at.strftime("%Y-%m-%d"), inline=True)
    embed.add_field(name="Region", value=str(guild.region).title(), inline=True)
    
    await ctx.send(embed=embed)

@bot.event
async def on_command_error(ctx, error):
    """Handle command errors"""
    if isinstance(error, commands.CommandNotFound):
        embed = discord.Embed(
            title="❌ Command Not Found",
            description="That command doesn't exist! Use `!help` to see available commands.",
            color=0xff0000
        )
        await ctx.send(embed=embed)
    
    elif isinstance(error, commands.MissingRequiredArgument):
        embed = discord.Embed(
            title="❌ Missing Argument",
            description=f"Missing required argument: {error.param}",
            color=0xff0000
        )
        await ctx.send(embed=embed)
    
    elif isinstance(error, commands.MissingPermissions):
        embed = discord.Embed(
            title="❌ Missing Permissions",
            description="You don't have permission to use this command!",
            color=0xff0000
        )
        await ctx.send(embed=embed)
    
    else:
        embed = discord.Embed(
            title="❌ Error",
            description=f"An error occurred: {str(error)}",
            color=0xff0000
        )
        await ctx.send(embed=embed)

# Run the bot
if __name__ == "__main__":
    token = os.getenv('DISCORD_BOT_TOKEN')
    if not token:
        print("Error: DISCORD_BOT_TOKEN not found in environment variables!")
        print("Please create a .env file with your bot token.")
    else:
        bot.run(token)
