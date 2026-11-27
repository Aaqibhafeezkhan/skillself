import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True

SCRIPT = Path(__file__).resolve().parents[1] / "skills" / "log-triage" / "scripts" / "group_traces.py"
SPEC = importlib.util.spec_from_file_location("group_traces", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TraceGroupingTests(unittest.TestCase):
    def test_repeated_traces_are_grouped_by_frequency(self):
        lines = [
            "2026-11-27T10:00:00.000Z ERROR PaymentTimeout: order_id=78125",
            "    at payment.Client.call(Client.java:88)",
            "2026-11-27T10:00:01.000Z ERROR PaymentTimeout: order_id=90215",
            "    at payment.Client.call(Client.java:88)",
            "2026-11-27T10:00:02.000Z ERROR CacheUnavailable: cache_id=14",
            "    at payment.Cache.read(Cache.java:21)",
        ]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "application.log"
            path.write_text("\n".join(lines) + "\n", encoding="utf-8")
            groups = MODULE.read_groups(path)
        self.assertEqual(groups[0][0], 2)
        self.assertEqual(groups[0][1], 1)

    def test_uuid_and_address_values_are_normalized(self):
        lines = [
            "2026-11-27T10:00:00Z ERROR SocketFailure: request_id=12345 uuid=7b3a8b5c-6a2f-4f14-9f24-1d2f9f12a001 address=0x7ffeeabc1234",
            "    at net.Socket.connect(Socket.java:10)",
            "2026-11-27T10:00:01Z ERROR SocketFailure: request_id=67890 uuid=52e2e4bc-1c49-4a5a-9a7a-2d1c1a0b0011 address=0x7ffeeabc2345",
            "    at net.Socket.connect(Socket.java:10)",
        ]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "application.log"
            path.write_text("\n".join(lines) + "\n", encoding="utf-8")
            groups = MODULE.read_groups(path)
        self.assertEqual(len(groups), 1)
        self.assertEqual(groups[0][0], 2)

    def test_empty_input_has_no_groups(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "empty.log"
            path.write_text("normal informational line\n", encoding="utf-8")
            self.assertEqual(MODULE.read_groups(path), [])


if __name__ == "__main__":
    unittest.main()
