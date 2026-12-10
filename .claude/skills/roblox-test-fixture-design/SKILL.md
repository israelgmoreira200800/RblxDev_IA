---
name: roblox-test-fixture-design
description: Build repeatable Studio test fixtures and scenarios for combat, movement and relic abilities without shipping debug artifacts.
---

# Studio test fixtures

1. Convert the request into deterministic cases in `qa/TEST_MATRIX.csv`, each with setup, action, expected server state and cleanup.
2. Use a disposable local test copy or Studio test server. Place a single target, two targets and a miss lane at known positions without modifying approved hitboxes.
3. Instrument server-confirmed hit/damage once per event; compare health, attacker credit, cooldown, mark state and timer cleanup with Output.
4. Run repeated full combos, interruption, death/respawn and two-client cases. Return temporary debug indicators to disabled/off and remove test-only instances from normal play.
5. Report cases actually run, observed results and open risks. Never call a template a passed test.
