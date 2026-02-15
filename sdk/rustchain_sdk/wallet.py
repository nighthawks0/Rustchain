import hashlib
from typing import Tuple
try:
    from nacl.signing import SigningKey, VerifyKey
    from nacl.encoding import HexEncoder
    HAVE_NACL = True
except ImportError:
    HAVE_NACL = False

class Wallet:
    """
    Handles RustChain wallet operations: key generation, address derivation, and signing.
    """
    def __init__(self, private_key_hex: str = None):
        if not HAVE_NACL:
            raise ImportError("PyNaCl is required for wallet operations. Install with 'pip install pynacl'")
        
        if private_key_hex:
            self.signing_key = SigningKey(bytes.fromhex(private_key_hex))
        else:
            self.signing_key = SigningKey.generate()
            
        self.verify_key = self.signing_key.verify_key
        self.public_key_hex = self.verify_key.encode(encoder=HexEncoder).decode()
        self.private_key_hex = self.signing_key.encode(encoder=HexEncoder).decode()
        self.address = self._derive_address()

    def _derive_address(self) -> str:
        """RTC address = RTC + first 40 chars of SHA256(pubkey)"""
        pub_bytes = bytes.fromhex(self.public_key_hex)
        pub_hash = hashlib.sha256(pub_bytes).hexdigest()[:40]
        return f"RTC{pub_hash}"

    def sign(self, message: bytes) -> str:
        """Sign a message and return the hex signature."""
        signed = self.signing_key.sign(message)
        return signed.signature.hex()

    @classmethod
    def create(cls) -> "Wallet":
        """Generate a new random wallet."""
        return cls()

    @classmethod
    def from_private_key(cls, hex_str: str) -> "Wallet":
        """Load a wallet from a private key hex string."""
        return cls(hex_str)
