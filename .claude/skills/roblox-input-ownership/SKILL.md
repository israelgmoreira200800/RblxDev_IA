---
name: roblox-input-ownership
description: Map Roblox keyboard, mouse, gamepad and touch input ownership before adding an ability binding or changing combat controls.
---

# Input ownership

1. Inventory ContextActionService, UserInputService, GUI buttons and existing input controllers in the open place. Document keys and action priorities, including E, M1, Shift and dash.
2. Trace input through client request, remote, server validation and state transition. A client press may request activation but never provide trusted target or damage.
3. Choose an isolated action name and binding policy for the new relic, with explicit equip/disable and UI focus behavior. Avoid duplicate listeners across respawn.
4. Test keyboard/mouse, gamepad and touch as applicable, including menus, chat focus, death, unequip and rapid repeated presses.
5. Record conflicts and fix at the common input layer. Keep approved movement, camera and hitboxes unchanged unless the user asks for those changes.
