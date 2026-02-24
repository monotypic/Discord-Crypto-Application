import discord; from discord.ext import commands; import config; import asyncio; from pathlib import Path

intents = discord.Intents.default(); intents.message_content = True; intents.guilds = True; intents.dm_messages = True

bot = commands.Bot(command_prefix="/", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot logged in as {bot.user}"); print(f"Status: {config.BOT_STATUS}")
    
    # Set bot status
    activity = discord.Activity(type=discord.ActivityType.watching, name=config.BOT_STATUS)
    await bot.change_presence(activity=activity)
    
    # Load all cogs
    cogs_dir = Path(__file__).parent / "cogs"
    cog_count = 0
    
    for cog_file in cogs_dir.glob("*.py"):
        if cog_file.name.startswith("_"):
            continue
        
        cog_name = f"cogs.{cog_file.stem}"
        try:
            await bot.load_extension(cog_name)
            print(f"Loaded {cog_name}")
            cog_count += 1
        except Exception as e:
            print(f"Failed to load {cog_name}: {e}")
    
    # Sync slash commands
    try:
        synced = await bot.tree.sync()
        print(f"🔄 Synced {len(synced)} slash commands")
    except Excepn as e:
        print(f"❌ Failed to sync commands: {e}")
    
    print(f"Loaded {cog_count} cogs")


@bot.event
async def on_command_error(ctx: commands.Context, error: commands.CommandError):
    """Handle command errors."""
    if isinstance(error, commands.CommandNotFound):
        embed = discord.Embed(
            title="❌ Command Not Found",
            description=f"Use `{config.COMMAND_PREFIX}help_crypto` for available commands",
            color=discord.Color.red(),
        )
    elif isinstance(error, commands.MissingRequiredArgument):
        embed = discord.Embed(
            title="❌ Missing Arguments",
            description=str(error),
            color=discord.Color.red(),
        )
    else:
        embed = discord.Embed(
            title="❌ Error",
     tree.command(name="ping", description="Check bot latency")
async def ping(interaction: discord.Interaction):
    latency = round(bot.latency * 1000)
    embed = discord.Embed(
        title="Pong!",
        description=f"Latency: {latency}ms",
        color=discord.Color.blurple(),
    )
    await interaction.response.send_messageatency."""
    latency = round(bot.latency * 1000)
    embed = discord.Embed(
        title="🏓 Pong!",
        description=f"Latency: {latency}ms",
        color=discord.Color.blurple(),
    )
    await ctx.send(embed=embed)


def main():
    if not config.DISCORD_TOKEN:
        print("Error: DISCORD_TOKEN not set in .env file")
        return
    
    print("Starting Crypto Discord App...")
    print(f"Supported chains: {', '.join(config.CHAINS.keys())}")
    
    try:
        bot.run(config.DISCORD_TOKEN)
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
