import os; from pathlib import Path; from dotenv import load_dotenv

load_dotenv(); DISCORD_TOKEN = os.getenv("DISCORD_TOKEN", ""); COMMAND_PREFIX = os.getenv("COMMAND_PREFIX", "!"); BOT_STATUS = os.getenv("BOT_STATUS", "Tracking crypto 📊")

API_KEYS = {"etherscan": os.getenv("ETHERSCAN_API_KEY", ""), "polygonscan": os.getenv("POLYGONSCAN_API_KEY", ""), "arbiscan": os.getenv("ARBISCAN_API_KEY", ""), "blockscan": os.getenv("BLOCKSCAN_API_KEY", ""), "coingecko": os.getenv("COINGECKO_API_KEY", "")}

CHAINS = {"ethereum": {"name": "Ethereum", "chain_id": 1, "explorer": "https://etherscan.io", "rpc": "https://eth.blockscout.com", "api_key": API_KEYS["etherscan"]}, "polygon": {"name": "Polygon", "chain_id": 137, "explorer": "https://polygonscan.com", "rpc": "https://polygon-rpc.com", "api_key": API_KEYS["polygonscan"]}, "arbitrum": {"name": "Arbitrum", "chain_id": 42161, "explorer": "https://arbiscan.io", "rpc": "https://arb1.arbitrum.io/rpc", "api_key": API_KEYS["arbiscan"]}, "bsc": {"name": "Binance Smart Chain", "chain_id": 56, "explorer": "https://bscscan.com", "rpc": "https://bsc-dataseed1.binance.org:8545", "api_key": API_KEYS["blockscan"]}, "optimism": {"name": "Optimism", "chain_id": 10, "explorer": "https://optimistic.etherscan.io", "rpc": "https://mainnet.optimism.io", "api_key": API_KEYS["blockscan"]}, "base": {"name": "Base", "chain_id": 8453, "explorer": "https://basescan.org", "rpc": "https://mainnet.base.org", "api_key": API_KEYS["blockscan"]}}

DATA_DIR = Path(__file__).parent / "data"; ADDRESSES_FILE = DATA_DIR / "addresses.json"; ALERTS_FILE = DATA_DIR / "alerts.json"; PORTFOLIO_FILE = DATA_DIR / "portfolio.json"; DATA_DIR.mkdir(parents=True, exist_ok=True)
