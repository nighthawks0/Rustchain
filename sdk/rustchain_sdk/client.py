import requests
import json
import time
from typing import List, Optional, Dict, Any
from .models import HealthStatus, EpochInfo, MinerInfo, Balance, TransferResponse, AttestationResponse
from .exceptions import APIError, AuthenticationError, InsufficientBalanceError, VMDetectedError
from .wallet import Wallet

class RustChainClient:
    """
    Official Python SDK for the RustChain Proof-of-Antiquity network.
    """
    def __init__(self, base_url: str = "https://50.28.86.131", verify_ssl: bool = False, timeout: int = 15):
        self.base_url = base_url.rstrip('/')
        self.verify_ssl = verify_ssl
        self.timeout = timeout
        self.session = requests.Session()
        
        if not verify_ssl:
            import urllib3
            urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

    def _request(self, method: str, endpoint: str, **kwargs) -> Dict[str, Any]:
        url = f"{self.base_url}{endpoint}"
        if 'timeout' not in kwargs:
            kwargs['timeout'] = self.timeout
            
        try:
            response = self.session.request(method, url, verify=self.verify_ssl, **kwargs)
            
            # Handle error responses with detailed JSON info
            if not response.ok:
                try:
                    error_data = response.json()
                    error_code = error_data.get('error')
                    detail = error_data.get('details') or error_data.get('message')
                    
                    if error_code == 'VM_DETECTED':
                        raise VMDetectedError(f"Attestation failed: {detail}", code=error_code, detail=detail)
                    elif error_code == 'INVALID_SIGNATURE':
                        raise AuthenticationError("Invalid signature provided")
                    elif error_code == 'INSUFFICIENT_BALANCE':
                        raise InsufficientBalanceError("Insufficient RTC balance for transfer")
                    elif error_code == 'REPLAY_DETECTED':
                        raise APIError(f"Replay attack detected: {detail}", code=error_code)
                    
                    raise APIError(f"API Error ({response.status_code}): {error_code or response.text}", code=error_code, detail=detail)
                except (ValueError, AttributeError):
                    response.raise_for_status()

            return response.json()
        except requests.exceptions.RequestException as e:
            raise APIError(f"Connection failed: {e}")

    def health(self) -> HealthStatus:
        """Check node health and version."""
        data = self._request("GET", "/health")
        return HealthStatus(**data)

    def epoch(self) -> EpochInfo:
        """Get current epoch details."""
        data = self._request("GET", "/epoch")
        return EpochInfo(**data)

    def miners(self) -> List[MinerInfo]:
        """List all active/enrolled miners."""
        data = self._request("GET", "/api/miners")
        return [MinerInfo(**item) for item in data]

    def balance(self, miner_id: str) -> Balance:
        """Check RTC balance for a miner."""
        params = {"miner_id": miner_id}
        data = self._request("GET", "/wallet/balance", params=params)
        return Balance(**data)

    def transfer(self, wallet: Wallet, to_address: str, amount_rtc: float, memo: str = "") -> TransferResponse:
        """
        Sign and execute a transfer of RTC.
        This method handles local signing, nonce generation, and payload formatting.
        """
        nonce = int(time.time() * 1000) # Millisecond nonce
        
        # Format required by /wallet/transfer/signed
        tx_data = {
            "from": wallet.address,
            "to": to_address,
            "amount": amount_rtc,
            "memo": memo,
            "nonce": str(nonce)
        }
        
        # Canonical JSON string for signing
        message = json.dumps(tx_data, sort_keys=True, separators=(",", ":")).encode()
        signature = wallet.sign(message)
        
        payload = {
            "from_address": wallet.address,
            "to_address": to_address,
            "amount_rtc": amount_rtc,
            "nonce": nonce,
            "signature": signature,
            "public_key": wallet.public_key_hex,
            "memo": memo
        }
        
        data = self._request("POST", "/wallet/transfer/signed", json=payload)
        return TransferResponse(**data)

    def submit_attestation(self, wallet: Wallet, device_info: Dict[str, Any], fingerprint: Dict[str, Any]) -> AttestationResponse:
        """
        Submit hardware fingerprint for epoch enrollment.
        """
        # Re-using the same signature logic if needed, or custom per API
        payload = {
            "miner_id": wallet.address,
            "device": device_info,
            "fingerprint": fingerprint,
            "public_key": wallet.public_key_hex
        }
        
        # Signing the entire payload as a string
        message = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
        payload["signature"] = wallet.sign(message)
        
        data = self._request("POST", "/attest/submit", json=payload)
        return AttestationResponse(**data)
