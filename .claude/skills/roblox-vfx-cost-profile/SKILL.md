---
name: roblox-vfx-cost-profile
description: Measure Roblox ability VFX cost across desktop and mobile with repeatable baselines; use for bursts, beams, textures, simultaneous abilities, and leaks.
---

# VFX cost profile

1. Start with `budget/VFX_BUDGET.csv` and `budget/MEASUREMENT.md`. Take baseline frame time, memory, rendering and script cost on the target hardware before enabling the effect.
2. Test a single effect, repeated casts, and the expected simultaneous worst case. Record active particle count, emitters, beams, trails, dynamic lights, textures, lifetime and cleanup.
3. Capture MicroProfiler or Studio performance evidence for spikes and compare 1% low frame behavior. A raw emitter count in a showcase is not a target budget.
4. Prefer lowering overdraw, duplicate texture/material work and persistent emitters before reducing the key impact frame. Add reduced graphics/mobile variants without changing server damage.
5. Recheck after death/respawn and repeated use; count remaining connections and instances. Record measured values and test device; leave cells blank when unmeasured.
