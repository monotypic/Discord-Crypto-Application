import discord; from discord.ext import commands; from utils.crypto_api import CryptoAPI; from utils.formatting import format_balance_embed, format_transaction_embed, truncate_address; from utils.address_manager import AddressManager; import config

class TransactionCommands(commands.Cog):
    def __init__(self, bot: commands.Bot): self.bot = bot; self.address_manager = AddressManager()
    @discord.app_commands.command(name="balance", description="Check balance on a chain")
    @discord.app_commands.describe(chain="Blockchain network", address="Address or saved label")
    async def check_balance(self, interaction: discord.Interaction, chain: str, address: str):
        await interaction.response.defer(); chain = chain.lower()
        if chain not in config.CHAINS: embed = discord.Embed(title="Error", description=f"Chain '{chain}' not supported.", color=discord.Color.red()); await interaction.followup.send(embed=embed); return
        resolved_address = self.address_manager.get_address(str(interaction.user.id), chain, address) or address
        async with CryptoAPI() as api: result = await api.get_address_balance(chain, resolved_address)
        embed = format_balance_embed(result)
        if embed: await interaction.followup.send(embed=embed)
    @discord.app_commands.command(name="tx", description="Look up a transaction")
    @discord.app_commands.describe(chain="Blockchain network", tx_hash="Transaction hash")
    async def check_transaction(self, interaction: discord.Interaction, chain: str, tx_hash: str):
        await interaction.response.defer(); chain = chain.lower()
        if chain not in config.CHAINS: embed = discord.Embed(title="Error", description=f"Chain '{chain}' not supported.", color=discord.Color.red()); await interaction.followup.send(embed=embed); return
        async with CryptoAPI() as api: result = await api.get_transaction_details(chain, tx_hash)
        embed = format_transaction_embed(result)
        if embed: await interaction.followup.send(embed=embed)
    @discord.app_commands.command(name="token", description="Check token balance")
    @discord.app_commands.describe(chain="Blockchain network", token_address="Token address", holder_address="Address or label")
    async def check_token(self, interaction: discord.Interaction, chain: str, token_address: str, holder_address: str):
        await interaction.response.defer(); chain = chain.lower()
        if chain not in config.CHAINS: embed = discord.Embed(title="Error", description=f"Chain '{chain}' not supported.", color=discord.Color.red()); await interaction.followup.send(embed=embed); return
        resolved_address = self.address_manager.get_address(str(interaction.user.id), chain, holder_address) or holder_address
        async with CryptoAPI() as api: result = await api.get_token_balance(chain, resolved_address, token_address)
        if "error" in result: embed = discord.Embed(title="Error", description=result["error"], color=discord.Color.red())
        else: embed = discord.Embed(title="Token Balance", color=discord.Color.blue()); embed.add_field(name="Chain", value=result["chain"].upper(), inline=True); embed.add_field(name="Token", value=f"`{truncate_address(result['token'])}`", inline=True); embed.add_field(name="Balance", value=str(result["balance"]), inline=False)
        await interaction.followup.send(embed=embed)
    @discord.app_commands.command(name="help_crypto", description="Show crypto bot commands")
    async def help_crypto(self, interaction: discord.Interaction):
        await interaction.response.defer(); embed = discord.Embed(title="Crypto Bot", description="Slash commands for blockchain data", color=discord.Color.blurple()); embed.add_field(name="/balance", value="Check native coin balance", inline=False); embed.add_field(name="/tx", value="Look up transaction", inline=False); embed.add_field(name="/token", value="Check token balance", inline=False); embed.add_field(name="/add", value="Save address", inline=False); embed.add_field(name="/remove", value="Remove address", inline=False); embed.add_field(name="/list", value="Show saved addresses", inline=False); embed.add_field(name="/portfolio_*", value="Manage portfolios", inline=False); embed.add_field(name="/supported_chains", value="View supported chains", inline=False); await interaction.followup.send(embed=embed)
async def setup(bot: commands.Bot): await bot.add_cog(TransactionCommands(bot))
