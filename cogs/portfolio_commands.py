import discord; from discord.ext import commands; from utils.address_manager import PortfolioManager; from utils.formatting import format_portfolio_embed


class PortfolioCommands(commands.Cog):
    
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self.portfolio_manager = PortfolioManager()
    
    @discord.app_commands.command(name="portfolio_create", description="Create a new portfolio")
    @discord.app_commands.describe(
        name="Name for your portfolio",
        description="Optional description for this portfolio"
    )
    async def create_portfolio(self, interaction: discord.Interaction, name: str, description: str = ""):
        await interaction.response.defer()
        
        success, message = self.portfolio_manager.add_portfolio(str(interaction.user.id), name, description)
        
        embed = discord.Embed(
            title="✅ Portfolio Created" if success else "❌ Error",
            descripPortfolio Created" if success else "Error",
            description=message,
            color=discord.Color.green() if success else discord.Color.red(),
        )
        await interaction.followup.send(embed=embed)
    
    @discord.app_commands.command(name="portfolio_view", description="View a portfolio")
    @discord.app_commands.describe(
        name="Name of the portfolio to view"
    )
    async def view_portfolio(self, interaction: discord.Interaction, name: str):
        await interaction.response.defer()
        
        portfolio = self.portfolio_manager.get_portfolio(str(interaction.user.id), name)
        
        if not portfolio:
            embed = discord.Embed(
                title="Error",
                description=f"Portfolio '{name}' not found",
                color=discord.Color.red(),
            )
        else:
            embed = format_portfolio_embed(portfolio, name)
        
        await interaction.followup.send(embed=embed)
    
    @discord.app_commands.command(name="portfolio_list", description="List all portfolios")
    async def list_portfolios(self, interaction: discord.Interaction):
        await interaction.response.defer()
        
        portfolios = self.portfolio_manager.list_portfolios(str(interaction.user.id))
        
        if not portfolios:
            description = "No portfolios created yet. Use `/portfolio_create` to create one."
        else:
            description = "\n".join([f"• {p}" for p in portfolios])
        
        embed = discord.Embed(
            title="Your Portfolios",
            description=description,
            color=discord.Color.gold(),
        )
        await interaction.followup.send(embed=embed)
    
    @discord.app_commands.command(name="portfolio_add", description="Add holding to portfolio")
    @discord.app_commands.describe(
        portfolio="Name of the portfolio",
        chain="Blockchain network (ethereum, polygon, arbitrum, bsc, optimism, base)",
        label="Label for this holding",
        amount="Amount of tokens/coins"
    )
    async def add_holding(self, interaction: discord.Interaction, portfolio: str, chain: str, label: str, amount: float):
        
        success, message = self.portfolio_manager.add_holding(str(interaction.user.id), portfolio, chain.lower(), label, amount)
        
        embed = discord.Embed(
            title="✅ Holding Added" if success else "❌ Error",
            description=message,
            color=discord.Color.green() if success else discord.Color.red(),
        )Holding Added" if success else "Error",
            description=message,
            color=discord.Color.green() if success else discord.Color.red(),
        )
        await interaction.followup.send(embed=embed)


async def setup(bot: commands.Bot):