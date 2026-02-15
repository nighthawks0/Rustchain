from dataclasses import dataclass
from typing import List, Optional, Dict, Any

@dataclass
class HealthStatus:
    ok: bool
    version: str
    uptime_s: int
    db_rw: bool
    backup_age_hours: float
    tip_age_slots: int

@dataclass
class EpochInfo:
    epoch: int
    slot: int
    blocks_per_epoch: int
    epoch_pot: float
    enrolled_miners: int

@dataclass
class MinerInfo:
    miner: str
    device_family: str
    device_arch: str
    hardware_type: str
    antiquity_multiplier: float
    entropy_score: float
    last_attest: int

@dataclass
class Balance:
    miner_id: str
    amount_rtc: float
    amount_i64: int

@dataclass
class TransferResponse:
    ok: bool
    tx_hash: Optional[str] = None
    new_balance: Optional[int] = None
    error: Optional[str] = None
    phase: Optional[str] = None
    pending_id: Optional[int] = None
    from_address: Optional[str] = None
    to_address: Optional[str] = None
    amount_rtc: Optional[float] = None
    confirms_at: Optional[int] = None

@dataclass
class AttestationResponse:
    ok: bool
    ticket_id: Optional[str] = None
    status: Optional[str] = None
    device: Optional[Dict[str, Any]] = None
    fingerprint_passed: bool = False
    error: Optional[str] = None
