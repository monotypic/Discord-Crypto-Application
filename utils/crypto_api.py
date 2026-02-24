import aiohttp; import asyncio; from typing import Dict, List, Optional, Tuple; from decimal import Decimal; import config

class CryptoAPI:
    
    def __init__(self):
        self.session: Optional[aiohttp.ClientSession] = None
        self.chains = config.CHAINS
    
    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()
    
    async def get_address_balance(self, chain: str, address: str) -> Dict:
        """Get native coin balance for an address."""
        if chain not in self.chains:
            return {"error": f"Chain '{chain}' not supported"}
        
        chain_config = self.chains[chain]
        
        if not self.session:
            self.session = aiohttp.ClientSession()
        
        try:
            if chain in ["ethereum", "polygon", "arbitrum", "optimism", "base"]:
                return await self._get_etherscan_balance(address, chain, chain_config)
            elif chain == "bsc":
                return await self._get_bscscan_balance(address, chain_config)
            else:
                return {"error": f"Unsupported chain: {chain}"}
        except Exception as e:
            return {"error": str(e)}
    
    async def _get_etherscan_balance(self, address: str, chain: str, chain_config: Dict) -> Dict:
        """Get balance from Etherscan-compatible APIs."""
        if not chain_config["api_key"]:
            return {"error": f"API key not configured for {chain}"}
        
        api_url_map = {
            "ethereum": "https://api.etherscan.io/api",
            "polygon": "https://api.polygonscan.com/api",
            "arbitrum": "https://api.arbiscan.io/api",
            "optimism": "https://api-optimistic.etherscan.io/api",
            "base": "https://api.basescan.org/api",
        }
        
        api_url = api_url_map.get(chain)
        if not api_url:
            return {"error": f"API URL not found for {chain}"}
        
        params = {
            "module": "account",
            "action": "balance",
            "address": address,
            "tag": "latest",
            "apikey": chain_config["api_key"],
        }
        
        async with self.session.get(api_url, params=params) as response:
            data = await response.json()
            
            if data.get("status") == "1":
                balance_wei = int(data.get("result", 0))
                balance_eth = balance_wei / 1e18
                return {
                    "chain": chain,
                    "address": address,
                    "balance": balance_eth,
                    "symbol": "ETH" if chain == "ethereum" else chain.upper(),
                    "success": True,
                }
            else:
                return {"error": data.get("message", "Balance lookup failed")}
    
    async def _get_bscscan_balance(self, address: str, chain_config: Dict) -> Dict:
        """Get balance from BSCScan."""
        if not chain_config["api_key"]:
            return {"error": "API key not configured for BSC"}
        
        params = {
            "module": "account",
            "action": "balance",
            "address": address,
            "tag": "latest",
            "apikey": chain_config["api_key"],
        }
        
        async with self.session.get("https://api.bscscan.com/api", params=params) as response:
            data = await response.json()
            
            if data.get("status") == "1":
                balance_wei = int(data.get("result", 0))
                balance_bnb = balance_wei / 1e18
                return {
                    "chain": "bsc",
                    "address": address,
                    "balance": balance_bnb,
                    "symbol": "BNB",
                    "success": True,
                }
            else:
                return {"error": data.get("message", "Balance lookup failed")}
    
    async def get_transaction_details(self, chain: str, tx_hash: str) -> Dict:
        """Get transaction details."""
        if chain not in self.chains:
            return {"error": f"Chain '{chain}' not supported"}
        
        chain_config = self.chains[chain]
        
        if not self.session:
            self.session = aiohttp.ClientSession()
        
        try:
            if chain in ["ethereum", "polygon", "arbitrum", "optimism", "base"]:
                return await self._get_etherscan_tx(tx_hash, chain, chain_config)
            elif chain == "bsc":
                return await self._get_bscscan_tx(tx_hash, chain_config)
            else:
                return {"error": f"Unsupported chain: {chain}"}
        except Exception as e:
            return {"error": str(e)}
    
    async def _get_etherscan_tx(self, tx_hash: str, chain: str, chain_config: Dict) -> Dict:
        """Get transaction from Etherscan-compatible API."""
        if not chain_config["api_key"]:
            return {"error": f"API key not configured for {chain}"}
        
        api_url_map = {
            "ethereum": "https://api.etherscan.io/api",
            "polygon": "https://api.polygonscan.com/api",
            "arbitrum": "https://api.arbiscan.io/api",
            "optimism": "https://api-optimistic.etherscan.io/api",
            "base": "https://api.basescan.org/api",
        }
        
        api_url = api_url_map.get(chain)
        params = {
            "module": "proxy",
            "action": "eth_getTransactionByHash",
            "txhash": tx_hash,
            "apikey": chain_config["api_key"],
        }
        
        async with self.session.get(api_url, params=params) as response:
            data = await response.json()
            
            if data.get("result"):
                result = data["result"]
                value_wei = int(result.get("value", 0), 16)
                value_eth = value_wei / 1e18
                gas_price_wei = int(result.get("gasPrice", 0), 16)
                gas = int(result.get("gas", 0), 16)
                gas_cost = (gas_price_wei * gas) / 1e18
                
                return {
                    "chain": chain,
                    "hash": tx_hash,
                    "from": result.get("from"),
                    "to": result.get("to"),
                    "value": value_eth,
                    "gas_price": gas_price_wei / 1e9,  # in gwei
                    "gas_limit": gas,
                    "gas_cost": gas_cost,
                    "nonce": int(result.get("nonce", 0), 16),
                    "success": True,
                    "explorer_url": f"{chain_config['explorer']}/tx/{tx_hash}",
                }
            else:
                return {"error": "Transaction not found"}
    
    async def _get_bscscan_tx(self, tx_hash: str, chain_config: Dict) -> Dict:
        """Get transaction from BSCScan."""
        if not chain_config["api_key"]:
            return {"error": "API key not configured for BSC"}
        
        params = {
            "module": "proxy",
            "action": "eth_getTransactionByHash",
            "txhash": tx_hash,
            "apikey": chain_config["api_key"],
        }
        
        async with self.session.get("https://api.bscscan.com/api", params=params) as response:
            data = await response.json()
            
            if data.get("result"):
                result = data["result"]
                value_wei = int(result.get("value", 0), 16)
                value_bnb = value_wei / 1e18
                gas_price_wei = int(result.get("gasPrice", 0), 16)
                gas = int(result.get("gas", 0), 16)
                gas_cost = (gas_price_wei * gas) / 1e18
                
                return {
                    "chain": "bsc",
                    "hash": tx_hash,
                    "from": result.get("from"),
                    "to": result.get("to"),
                    "value": value_bnb,
                    "gas_price": gas_price_wei / 1e9,  # in gwei
                    "gas_limit": gas,
                    "gas_cost": gas_cost,
                    "nonce": int(result.get("nonce", 0), 16),
                    "success": True,
                    "explorer_url": f"{chain_config['explorer']}/tx/{tx_hash}",
                }
            else:
                return {"error": "Transaction not found"}
    
    async def get_token_balance(self, chain: str, address: str, token_address: str) -> Dict:
        """Get ERC20 token balance."""
        if chain not in self.chains:
            return {"error": f"Chain '{chain}' not supported"}
        
        chain_config = self.chains[chain]
        
        if not self.session:
            self.session = aiohttp.ClientSession()
        
        if not chain_config["api_key"]:
            return {"error": f"API key not configured for {chain}"}
        
        try:
            if chain in ["ethereum", "polygon", "arbitrum", "optimism", "base"]:
                return await self._get_etherscan_token(address, token_address, chain, chain_config)
            elif chain == "bsc":
                return await self._get_bscscan_token(address, token_address, chain_config)
            else:
                return {"error": f"Unsupported chain: {chain}"}
        except Exception as e:
            return {"error": str(e)}
    
    async def _get_etherscan_token(self, address: str, token_address: str, chain: str, chain_config: Dict) -> Dict:
        """Get ERC20 token balance from Etherscan."""
        api_url_map = {
            "ethereum": "https://api.etherscan.io/api",
            "polygon": "https://api.polygonscan.com/api",
            "arbitrum": "https://api.arbiscan.io/api",
            "optimism": "https://api-optimistic.etherscan.io/api",
            "base": "https://api.basescan.org/api",
        }
        
        api_url = api_url_map.get(chain)
        params = {
            "module": "account",
            "action": "tokenbalance",
            "contractaddress": token_address,
            "address": address,
            "tag": "latest",
            "apikey": chain_config["api_key"],
        }
        
        async with self.session.get(api_url, params=params) as response:
            data = await response.json()
            
            if data.get("status") == "1":
                balance = int(data.get("result", 0))
                return {
                    "chain": chain,
                    "address": address,
                    "token": token_address,
                    "balance": balance,
                    "success": True,
                }
            else:
                return {"error": data.get("message", "Token balance lookup failed")}
    
    async def _get_bscscan_token(self, address: str, token_address: str, chain_config: Dict) -> Dict:
        """Get ERC20 token balance from BSCScan."""
        params = {
            "module": "account",
            "action": "tokenbalance",
            "contractaddress": token_address,
            "address": address,
            "tag": "latest",
            "apikey": chain_config["api_key"],
        }
        
        async with self.session.get("https://api.bscscan.com/api", params=params) as response:
            data = await response.json()
            
            if data.get("status") == "1":
                balance = int(data.get("result", 0))
                return {
                    "chain": "bsc",
                    "address": address,
                    "token": token_address,
                    "balance": balance,
                    "success": True,
                }
            else:
                return {"error": data.get("message", "Token balance lookup failed")}
