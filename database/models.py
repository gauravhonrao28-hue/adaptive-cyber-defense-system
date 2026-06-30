from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    Index
)

from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Attack(Base):

    __tablename__ = "attacks"

    id = Column(
        Integer,
        primary_key=True
    )

    ip_address = Column(String)

    attack_type = Column(String)

    risk_score = Column(Integer)

    created_at = Column(DateTime)

class BlockedIP(Base):

    __tablename__ = "blocked_ips"

    id = Column(
        Integer,
        primary_key=True
    )

    ip_address = Column(String)

    blocked_at = Column(DateTime)

Index(
    "idx_attack_ip",
    Attack.ip_address
)

Index(
    "idx_attack_type",
    Attack.attack_type
)