---
name: roblox-network-latency-qa
description: Test a Roblox combat ability under multiplayer latency and packet loss; use for client/server desync, duplicate damage, cooldowns, and hit confirmation.
---

# Network latency QA

1. Read `qa/STUDIO_RUNBOOK.md` and the current remote and server validation flow. Confirm the exact place, backup, and test mode.
2. Use Studio Server & Clients with two clients. Capture baseline M1 behavior, then repeat a confirmed hit, miss, simultaneous targets, interrupted combo, and death/respawn.
3. Use Studio Network Simulator settings to test realistic latency and packet loss where available. Record settings and client/server timestamps rather than attributing a desync to visuals alone.
4. Check that the server owns target, hit, damage, cooldown, and credit. Count server damage events, not only client impact feedback.
5. Compare Output, health changes, hit order, and cleanup before/after. Add case, observed result, and reproduction steps to `qa/TEST_MATRIX.csv`. Restore simulator settings and stop play mode.
