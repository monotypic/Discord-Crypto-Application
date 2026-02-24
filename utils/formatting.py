import discord; from typing import Dict, Optional

def format_balance_embed(balance_data: Dict) -> Optional[discord.Embed]: return discord.Embed(title="Error", description=balance_data["error"], color=discord.Color.red()) if "error" in balance_data else discord.Embed(title=f"Balance ({balance_data['chain'].upper()})", color=discord.Color.blue()).add_field(name="Address", value=f"`{balance_data['address']}`", inline=False).add_field(name="Balance", value=f"{balance_data['balance']:.6f} {balance_data['symbol']}", inline=False) or None


def format_transaction_embed(tx_data: Dict) -> Optional[discord.Embed]:
    if "error" in tx_data:
        embed = discord.Embed(title="Error", description=tx_data["error"], color=discord.Color.red())
        return embed
    
    embed = discord.Embed(
        title=f"Transaction Details ({tx_data['chain'].upper()})",
        url=tx_data.get("explorer_url", ""),
        color=discord.Color.green()
    )
    
    embed.add_field(name="Hash", value=f"`{tx_data['hash'][:16]}...`", inline=False)
    embed.add_field(name="From", value=f"`{tx_data.get('from', 'N/A')[:10]}...`", inline=True)
    embed.add_field(name="To", value=f"`{tx_data.get('to', 'N/A')[:10]}...`", inline=True)
    embed.add_field(
        name="Value",
        value=f"{tx_data['value']:.6f} {tx_data.get('symbol', tx_data['chain'].upper())}",
        inline=True
    )
    embed.add_field(name="Gas Price", value=f"{tx_data['gas_price']:.2f} Gwei", inline=True)
    embed.add_field(name="Gas Limit", value=str(tx_data['gas_limit']), inline=True)
    embed.add_field(name="Gas Cost", value=f"{tx_data['gas_cost']:.6f} ETH", inline=True)
    
    return embed


def format_portfolio_embed(portfolio: Dict, name: str) -> discord.Embed:
    """Create a formatted embed for portfolio information."""
    embed = discord.Embed(
        title=f"=portfolio.get("description", ""),
        color=discord.Color.gold()
    )
    
    if portfolio["holdings"]:
        for chain, holdings in portfolio["holdings"].items():
            holdings_text = "\n".join([f"  {label}: {amount}" for label, amount in holdings.items()])
            embed.add_field(name=f"{chain.upper()} Holdings", value=holdings_text or "No holdings", inline=False)
    else:
        embed.add_field(name="Holdings", value="No holdings yet", inline=False)
    
    return embed


def truncate_address(address: str, prefix_len: int = 6, suffix_len: int = 4) -> str:
    """Truncate an address for display."""
    if len(address) <= prefix_len + suffix_len:
        return address
    return f"{address[:prefix_len]}...{address[-suffix_len:]}"


def chain_emoji(chain: str) -> str:
    """Get emoji for chain."""
    emojis = {
        "ethereum": "⟠",
        "polygon": "ETH",
        "polygon": "POLY",
        "arbitrum": "ARB",
        "bsc": "BSC",
        "optimism": "OP",
        "base": "BASE",
    }
    return emojis.get(chain.lower(), "CHAIN