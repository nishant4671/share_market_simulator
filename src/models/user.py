"""User model and authentication (template).
Purpose: Define user/account data structure for portfolio/trade tracking.
Motivation: Keep user state separate from trading logic for scalability.
Technique: Use dataclass for type safety and serialization.
Requirements: `dataclasses`, `typing` (both stdlib).

Note: This is a placeholder. Extend with:
- User identity (username, email, password hash)
- Preferences (risk tolerance, notification settings)
- KYC/compliance fields if needed
"""

from dataclasses import dataclass, asdict
from typing import Optional
from datetime import datetime


@dataclass
class User:
    """Represents a Market Mastermind user/account.
    
    Attributes:
        user_id: Unique identifier (UUID or integer)
        username: Display name
        email: Contact email
        created_at: Account creation timestamp
        risk_tolerance: 1-5 scale (1=conservative, 5=aggressive)
    """
    user_id: str
    username: str
    email: str
    created_at: datetime = None
    risk_tolerance: int = 3
    
    def __post_init__(self):
        """Initialize defaults after dataclass construction."""
        if self.created_at is None:
            self.created_at = datetime.utcnow()
    
    def to_dict(self):
        """Convert user to dictionary for JSON serialization."""
        data = asdict(self)
        data['created_at'] = self.created_at.isoformat() if self.created_at else None
        return data
