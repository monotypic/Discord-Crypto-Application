import json; from typing import Dict, List, Optional; from pathlib import Path; import config


class AddressManager:
    def __init__(self): self.file_path = config.ADDRESSES_FILE; self.data = self._load()
    def _load(self) -> Dict: return json.load(open(self.file_path)) if self.file_path.exists() else {}
    def _save(self): open(self.file_path, "w").write(json.dumps(self.data, indent=2))
    
    def add_address(self, user_id: str, chain: str, label: str, address: str) -> tuple[bool, str]:
        """Add an address for a user."""
        if not self._is_valid_address(address):
            return False, "Invalid address format"
        
        if user_id not in self.data:
            self.data[user_id] = {}
        
        if chain not in self.data[user_id]:
            self.data[user_id][chain] = {}
        
        if label.lower() in [k.lower() for k in self.data[user_id][chain].keys()]:
            return False, f"Label '{label}' already exists for this chain"
        
        self.data[user_id][chain][label] = address
        self._save()
        return True, f"Address '{label}' added for {chain}"
    
    def remove_address(self, user_id: str, chain: str, label: str) -> tuple[bool, str]:
        """Remove an address for a user."""
        if user_id not in self.data or chain not in self.data[user_id]:
            return False, "No addresses found"
        
        if label not in self.data[user_id][chain]:
            return False, f"Label '{label}' not found"
        
        del self.data[user_id][chain][label]
        
        # Clean up empty entries
        if not self.data[user_id][chain]:
            del self.data[user_id][chain]
        if not self.data[user_id]:
            del self.data[user_id]
        
        self._save()
        return True, f"Address '{label}' removed"
    
    def get_addresses(self, user_id: str, chain: Optional[str] = None) -> Dict:
        """Get addresses for a user, optionally filtered by chain."""
        if user_id not in self.data:
            return {}
        
        if chain:
            return {chain: self.data[user_id].get(chain, {})}
        
        return self.data[user_id]
    
    def get_address(self, user_id: str, chain: str, label: str) -> Optional[str]:
        """Get a specific address."""
        return self.data.get(user_id, {}).get(chain, {}).get(label)
    
    def list_addresses(self, user_id: str) -> str:
        """Return formatted list of all user addresses."""
        if user_id not in self.data:
            return "No addresses saved yet."
        
        lines = ["**Your Saved Addresses:**\n"]
        for chain, labels in self.data[user_id].items():
            lines.append(f"**{chain.upper()}:**")
            for label, address in labels.items():
                short_addr = address[:6] + "..." + address[-4:]
                lines.append(f"  `{label}`: {short_addr}")
            lines.append("")
        
        return "\n".join(lines)
    
    @staticmethod
    def _is_valid_address(address: str) -> bool:
        """Check if address format is valid (basic check for Ethereum-style addresses)."""
        # This is a basic check; you might want to add more robust validation
        if len(address) == 42 and address.startswith("0x"):
            try:
                int(address, 16)
                return True
            except ValueError:
                return False
        return False


class PortfolioManager:
    """Manage user crypto portfolios."""
    
    def __init__(self):
        self.file_path = config.PORTFOLIO_FILE
        self.data = self._load()
    
    def _load(self) -> Dict:
        """Load portfolio data from JSON file."""
        if self.file_path.exists():
            try:
                with open(self.file_path, "r") as f:
                    return json.load(f)
            except json.JSONDecodeError:
                return {}
        return {}
    
    def _save(self):
        """Save portfolio to JSON file."""
        with open(self.file_path, "w") as f:
            json.dump(self.data, f, indent=2)
    
    def add_portfolio(self, user_id: str, name: str, description: str = "") -> tuple[bool, str]:
        """Create a new portfolio."""
        if user_id not in self.data:
            self.data[user_id] = {}
        
        if name.lower() in [k.lower() for k in self.data[user_id].keys()]:
            return False, f"Portfolio '{name}' already exists"
        
        self.data[user_id][name] = {
            "description": description,
            "holdings": {},  # {chain: {label: amount}}
            "tracked_txs": [],  # Transaction hashes to track
        }
        self._save()
        return True, f"Portfolio '{name}' created"
    
    def add_holding(self, user_id: str, portfolio: str, chain: str, label: str, amount: float) -> tuple[bool, str]:
        """Add a holding to a portfolio."""
        if user_id not in self.data or portfolio not in self.data[user_id]:
            return False, "Portfolio not found"
        
        if chain not in self.data[user_id][portfolio]["holdings"]:
            self.data[user_id][portfolio]["holdings"][chain] = {}
        
        self.data[user_id][portfolio]["holdings"][chain][label] = amount
        self._save()
        return True, f"Added {amount} {label} to {portfolio}"
    
    def get_portfolio(self, user_id: str, portfolio: str) -> Optional[Dict]:
        """Get portfolio details."""
        return self.data.get(user_id, {}).get(portfolio)
    
    def list_portfolios(self, user_id: str) -> List[str]:
        """List all portfolios for a user."""
        if user_id not in self.data:
            return []
        return list(self.data[user_id].keys())


class AlertManager:
    """Manage price and transaction alerts."""
    
    def __init__(self):
        self.file_path = config.ALERTS_FILE
        self.data = self._load()
    
    def _load(self) -> Dict:
        """Load alerts from JSON file."""
        if self.file_path.exists():
            try:
                with open(self.file_path, "r") as f:
                    return json.load(f)
            except json.JSONDecodeError:
                return {}
        return {}
    
    def _save(self):
        """Save alerts to JSON file."""
        with open(self.file_path, "w") as f:
            json.dump(self.data, f, indent=2)
    
    def add_price_alert(self, user_id: str, token: str, price: float, condition: str) -> tuple[bool, str]:
        """Add a price alert (e.g., alert when ETH > 2000 or BTC < 30000)."""
        if user_id not in self.data:
            self.data[user_id] = {"price_alerts": [], "tx_alerts": []}
        
        if "price_alerts" not in self.data[user_id]:
            self.data[user_id]["price_alerts"] = []
        
        # condition: "above" or "below"
        alert = {"token": token, "price": price, "condition": condition}
        self.data[user_id]["price_alerts"].append(alert)
        self._save()
        return True, f"Alert set: {token} {condition} ${price}"
    
    def add_tx_alert(self, user_id: str, chain: str, address: str) -> tuple[bool, str]:
        """Add transaction alert for an address."""
        if user_id not in self.data:
            self.data[user_id] = {"price_alerts": [], "tx_alerts": []}
        
        if "tx_alerts" not in self.data[user_id]:
            self.data[user_id]["tx_alerts"] = []
        
        alert = {"chain": chain, "address": address}
        self.data[user_id]["tx_alerts"].append(alert)
        self._save()
        return True, f"Transaction alert added for {chain}"
    
    def get_alerts(self, user_id: str) -> Dict:
        """Get all alerts for a user."""
        if user_id not in self.data:
            return {"price_alerts": [], "tx_alerts": []}
        return self.data[user_id]
