import discord; from discord.ext import commands; from utils.address_manager import AddressManager; import config

class AddressCommands(commands.Cog):
    def __init__(self, bot: commands.Bot): self.bot = bot; self.address_manager = AddressManager()
    @discord.app_commands.command(name="add", description="Save a cryptocurrency address")
    @discord.app_commands.describe(chain="Blockchain network", label="Label for this address", address="Cryptocurrency address")
    async def add_address(self, interaction: discord.Interaction, chain: str, label: str, address: str):
        await interaction.response.defer(); success, msg = self.address_manager.add_address(str(interaction.user.id), chain.lower(), label, address); embed = discord.Embed(title="Added" if success else "Error", description=msg, color=discord.Color.green() if success else discord.Color.red()); await interaction.followup.send(embed=embed)
    @discord.app_commands.command(name="remove", description="Remove a saved address")
    @discord.app_commands.describe(chain="Blockchain network", label="Label of address to remove")
    async def remove_address(self, interaction: discord.Interaction, chain: str, label: str):
        await interaction.response.defer(); success, msg = self.address_manager.remove_address(str(interaction.user.id), chain.lower(), label); embed = discord.Embed(title="Removed" if success else "Error", description=msg, color=discord.Color.green() if success else discord.Color.red()); await interaction.followup.send(embed=embed)
    @discord.app_commands.command(name="list", description="List all your saved addresses")
    async def list_addresses(self, interaction: discord.Interaction):
        await interaction.response.defer(); txt = self.address_manager.list_addresses(str(interaction.user.id)); embed = discord.Embed(title="Addresses", description=txt, color=discord.Color.blue()); await interaction.followup.send(embed=embed)
    @discord.app_commands.command(name="supported_chains", description="List all supported chains")
    async def list_chains(self, interaction: discord.Interaction):
        await interaction.response.defer(); chains = "\n".join([f"• {v['name']} ({k})" for k, v in config.CHAINS.items()]); embed = discord.Embed(title="Chains", description=chains, color=discord.Color.blurple()); await interaction.followup.send(embed=embed)
async def setup(bot: commands.Bot): await bot.add_cog(AddressCommands(bot))