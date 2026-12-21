# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""TradeGit — a git-backed trading journal.

Local-first: the working copy is either a clone of a private GitHub repo or a
local-only git repository. Journal records are month-partitioned JSONL; a
derived SQLite index makes analysis fast without adding any third-party
dependency.
"""

__version__ = "0.1.0"
SCHEMA_VERSION = 1
