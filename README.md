# Crypto Discord Bot

Check crypto balances and look up transactions without leaving Discord. Works across Ethereum, Polygon, Arbitrum, Optimism, Base, and BSC.

## Features

- Check address balances with `/balance`
- Look up transactions with `/tx`
- Save addresses with labels so you don't have to remember wallet addresses
- Manage portfolios to track different holdings
- Works in DMs and servers
- Everything stored locally in JSON (no cloud, no BS)  

## Setup

Need Python 3.9+ and some free API keys.

1. Create a Discord bot at [Discord Developer Portal](https://discord.com/developers/applications)
   - New Application → Add Bot
   - Copy the token and enable Message Content Intent
   - OAuth2 → URL Generator: select `bot` and `applications.commands`
   - Permissions: Send Messages, Embed Links, Read Messages/View Channels
   - Invite the bot to your server

2. Get free API keys (just sign up and create one):
   - [Etherscan](https://etherscan.io/apis)
   - [Polygonscan](https://polygonscan.com/apis)
   - [Arbiscan](https://arbiscan.io/apis)
   - [BSCScan](https://bscscan.com/api)

3. Clone and run:
   ```bash
   git clone <this-repo>
   cd crypto_discord_bot
   pip install -r requirements.txt
   cp .env.example .env
   ```

4. Fill in `.env` with your Discord token and API keys

5. Run: `python main.py`

## Commands

- `/balance <chain> <address>` - Check a balance
- `/tx <chain> <tx_hash>` - Look up a transaction
- `/token <chain> <token_address> <holder_address>` - Check token balance
- `/add <chain> <label> <address>` - Save an address
- `/remove <chain> <label>` - Delete a saved address
- `/list <chain>` - Show your saved addresses
- `/portfolio_create <name>` - New portfolio
- `/portfolio_add <name> <address>` - Add holding to portfolio
- `/portfolio_view <name>` - View portfolio
- `/supported_chains` - See all chains  

## Supported Chains

Ethereum, Polygon, Arbitrum, Optimism, Base, Binance Smart Chain

## How It Works

Uses Etherscan-compatible APIs to fetch data. Uses Discord app commands so everything is just typing `/` and picking what you want.

Data is stored in `data/` folder as JSON files. That's it.

## Issues

If something doesn't work:
- Check your API keys are valid
- Make sure your `.env` file has the right tokens
- Run `/help_crypto` in Discord to see all commands
- Error messages are usually pretty clear about what went wrong

## License

MIT - do whatever you want with this

## Disclaimer

Always verify transactions on the blockchain explorer. Use at your own risk.
