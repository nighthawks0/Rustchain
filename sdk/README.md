# RustChain Python SDK

Official Python client for the [RustChain](https://github.com/Scottcjn/Rustchain) Proof-of-Antiquity network.

## Installation

```bash
pip install rustchain-sdk
```

## Quick Start

```python
from rustchain_sdk import RustChainClient, Wallet

# Connect to the live node
client = RustChainClient("https://50.28.86.131", verify_ssl=False)

# Load or generate a wallet
wallet = Wallet.from_private_key("your_hex_key") # Or Wallet.create()
print(f"Address: {wallet.address}")

# Check balance
balance = client.balance(wallet.address)
print(f"Balance: {balance.amount_rtc} RTC")

# Send RTC (SDK handles signing and nonce generation)
client.transfer(wallet, "RTC_RECIPIENT_ADDRESS", 1.0, memo="Coffee")
```

## Features

- **Local Signing**: Perform Ed25519 signatures locally without exposing private keys.
- **Node Health**: Check version and uptime.
- **Epoch Info**: Track slots and reward pots.
- **Miner List**: Discover active hardware on the network.
- **Wallet Management**: Query balances and perform signed transfers.
- **Attestation**: Submit hardware fingerprints for enrollment.
- **Strong Typing**: Dataclass-based models for all API responses.
- **Exception Tree**: Detailed error handling for rate limits, replay attacks, and authentication.

## License

MIT
