import unittest
from unittest.mock import patch, MagicMock
from rustchain_sdk import RustChainClient, APIError, AuthenticationError, Wallet
from rustchain_sdk.models import HealthStatus

class TestRustChainClient(unittest.TestCase):
    def setUp(self):
        self.client = RustChainClient(base_url="https://mock-node", verify_ssl=False)

    def test_wallet_creation(self):
        w = Wallet.create()
        self.assertTrue(w.address.startswith("RTC"))
        self.assertEqual(len(w.address), 43)
        self.assertEqual(len(w.public_key_hex), 64)

    def test_wallet_signing(self):
        w = Wallet.create()
        msg = b"hello world"
        sig = w.sign(msg)
        self.assertEqual(len(sig), 128)

    @patch('requests.Session.request')
    def test_transfer_call(self, mock_request):
        w = Wallet.create()
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.ok = True
        mock_response.json.return_value = {"ok": True, "tx_hash": "mock_hash"}
        mock_request.return_value = mock_response

        res = self.client.transfer(w, "RTC_RECIPIENT", 10.5, memo="test memo")
        self.assertTrue(res.ok)
        self.assertEqual(res.tx_hash, "mock_hash")
        
        # Verify request structure
        call_args = mock_request.call_args[1]
        payload = call_args['json']
        self.assertEqual(payload['from_address'], w.address)
        self.assertEqual(payload['amount_rtc'], 10.5)
        self.assertEqual(payload['public_key'], w.public_key_hex)
        self.assertTrue('signature' in payload)

if __name__ == '__main__':
    unittest.main()
