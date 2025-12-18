import discord
from discord.ext import commands
import random

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık')

@bot.tree.command(name="zar")
async def zar(interaction: discord.Interaction):
    await interaction.response.send_message(
        f"🎲 {random.randint(1,6)}"
    )


@bot.command()
async def hello(ctx):
    await ctx.send(f'Merhaba! Ben {bot.user}, bir Discord sohbet botuyum!')
  
@bot.group()
async def cool(ctx):
    """Says if a user is cool.
    In reality this just checks if a subcommand is being invoked.
    """
    if ctx.invoked_subcommand is None:
        await ctx.send(f'No, {ctx.subcommand_passed} is not cool')
      
bot.run("MTQ0NjU2MTM5ODgyNTE2MDgzNw.G71uJY.V56O6n8Re78dmNOufBcWYzxoe6XsfnL_EBv4Ak")


