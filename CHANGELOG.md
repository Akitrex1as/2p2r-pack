# 📋 Changes in the 2P2R pack

Newest first. The pack updates itself when the game starts. You need a new archive only when an entry says so.

---

## 21.12.2026: shaders edition

The pack now comes in two editions with the same content. The **standard** edition keeps the Nothirium renderer and is what you already have. The **shaders** edition uses the Demonica renderer and brings the Complementary Reimagined shader pack: black skies in space, volumetric clouds that differ on each planet, dust storms on Mars, glowing ores. It needs a graphics card with OpenGL 3.3. How to switch: [Shaders](https://github.com/Akitrex1as/2p2r-pack/wiki/Shaders).

In the shaders edition **P** turns shaders on and off, **Shift+P** opens the list of shader packs. These keys no longer clash with Hwyla, the goggles and JEI.

| Mod | Version |
|---|---|
| 2P2Rcompat | new build |
| Demonica | 0.9.1, shaders edition only |

---

## 20.12.2026: less smoke from burning oil

Lava touching oil or liquid methane now gives about a quarter of the smoke it gave before, so the game no longer stutters there.

---

## 20.12.2026: pack update

Fixed a crash caused by arrows and thrown items near bubble columns. The star map scrolls and lets you pick a star. No footstep sounds in a vacuum without the frequency module. On Titan smoke rises to the clouds. Phobos, Deimos and the sky seen from the Earth and Venus stations are drawn correctly. Preparation for shaders, which are still experimental.

| Mod | Version |
|---|---|
| 2P2Rcompat | new build |

---

## 20.12.2026: pack update

The frame of glass panes now runs exactly along the edge of the window on both sides.

| Mod | Version |
|---|---|
| 2P2Rcompat | new build |

---

## 19.12.2026: pack update

No more stripes between glass panes. JEI hides NASA Workbench recipes until you find the schematic.

| Mod | Version |
|---|---|
| 2P2Rcompat | new build |

---

## 19.12.2026: pack update

The jetpack no longer climbs above 328 blocks. Fixed an endless travel screen when changing worlds with the jetpack on.

| Mod | Version |
|---|---|
| 2P2Rcompat | new build |

---

## 19.12.2026: guide texts

The guide and the game's messages now use one Ukrainian word for torch everywhere.

---

## 19.12.2026: pack update

The sound of dust storms on Mars now takes less processor time. The rest is tidying up in the mod's code.

| Mod | Version |
|---|---|
| 2P2Rcompat | new build |

---

## 19.12.2026: pack update

Fixed missiles: when two fly at the same point, the second no longer freezes after the first one explodes.

| Mod | Version |
|---|---|
| 2P2Rcompat | new build |

---

## 18.12.2026: pack update

The game options have a new button, Visual Effects...: it lets you turn off the red screen at low health and other effects. Five death messages are translated.

Fixed respawning: if you have no bed on Earth, you now appear at the Earth's spawn after death, not on the Moon or another planet.

| Mod | Version |
|---|---|
| 2P2Rcompat | new build |

---

## 18.12.2026: pack update

Cleanroom now updates automatically.

On the first launch a window says that Cleanroom was updated. Close it and start the game again. You don't need a new archive.

| Mod | Version |
|---|---|
| Cleanroom | 0.7.20-alpha |
| AntiqueAtlasAutoMarker | 1.6.2.1 |

---

## 18.12.2026: mod updates

The pack updates itself, you don't need a new archive.

| Mod | Version |
|---|---|
| Better End Cities | 1.10.17 |
| Better Monuments | 1.12.0 |
| MixinBooter | 12.8 |

---

## 13.12.2026: Cleanroom 0.7.20 (a new instance is needed)

> ⚠️ The server has moved to **Cleanroom 0.7.20** and does not let old instances in. Send the bot `/join` and your name. It sends a new `2P2R.zip`: import it into Prism (**Add Instance → Import**) and play from the new instance.
> To keep your keys and graphics settings, copy `options.txt` from the old instance into the new one's `minecraft` folder.

### 🚀 Space

**Combat missiles**
- Built in GalaxySpace's Rocket Assembly from Galacticraft rocket parts. You need a missile schematic (found in Moon dungeon chests) and any TNT block as the warhead.
- The missile's texture shows which warhead it carries.
- Launch from the new Launch tab in the Mission Control Station (Galactic Research). Pick a missile on a nearby launch pad, the body and the X/Z coordinates. JEI and the mouse stay where they are while the tab is open.
- Anything missing for a launch is shown in red.
- A laser turret with a radar protects you from other players' missiles. The defence loads the chunks along the missile's path from the moment of launch.
- A Fun TNT nuclear explosion leaves a radiation zone for 3 game days.
- The instruction book has a new chapter on combat missiles with three diagrams.

**Atlas**
- 18 new markers. Galacticraft and GalaxySpace structures and space ruins are marked on the atlas automatically.

**Space suit and jetpack**
- The Orientation Module is no longer crafted from a plain recipe. A schematic opens its page in the NASA Workbench, and the schematic is found only in End city chests (about one in five).
- Without modules, a jetpack pointed sideways gives ordinary swimming in water (2.5 m/s): only your own effort, no energy used.
- A hit at more than 20 m/s drains the jetpack completely and can blow it up. The harder the hit and the fuller the charge, the higher the chance. The explosion destroys the jetpack, breaks blocks around it and badly or fatally hurts its owner.
- The gravity field no longer hides behind the suit's sleeves.
- Booster module: the description is now true. On the ground it almost doubles running speed (from 5.4 to 10.1 blocks per second).

**Worlds without an atmosphere**
- Gases disperse if there is open sky above them.
- Smoke and dust fly apart where there is no air.

### ❄️ World

**Snow (Snow! Real Magic)**
- Snow settles on lower stairs and slabs.
- It covers the tops of fences, walls and panes, runs down the sides of blocks and dusts the leaves of plants.
- In the cold, snow slowly buries nearby plants.
- Snow drifts into hollows, and there is fog while it snows.
- Future MC flowers, Quark saplings and glowing mushrooms can be covered by snow too.
- Frost on windows (Dynamic Surroundings) is drawn in 16×16 pixels. You can see it behind snow and on snowy panes.

**Ice**
- Ice melts where it is hot.
  - In deserts, mesas and savannas it turns into water.
  - In the Nether and on very hot planets it evaporates.
- An ice road through the Nether no longer gives 320 blocks per second.
- Packed ice, dense ice and Miranda's ice don't melt in deserts, mesas and savannas, so rare packed ice is worth keeping for a boat road through a desert. In the Nether and on very hot planets they evaporate as well.

**Other changes in the world**
- Elytra work in the Nether too.
- Fireworks stack to 16 (3 before).
- Updated End cities (Better End Cities 1.10.16) and ocean monuments (Better Monuments 1.11.16).

### ⌨️ Keys

- A new key layout without the numeric keypad and without KeyWizard conflicts. It is applied once, on the first launch.
- **Hwyla:** `O` shows or hides the tooltip. `Shift+R` and `Shift+U` show the recipe and uses of the block you look at.
- **FPS Reducer:** `End`.
- The key names of the GalaxySpace suit (helmet, chestplate, leggings and boots modules) and of the Flare profiler are now translated.
- The full list of keys is in the [encyclopedia](https://akitrex1as.github.io/2p2r-wiki/).

### 🖥 Interface and translation

- Now in Ukrainian:
  - Cleanroom's mod list;
  - Forge settings;
  - the `/forge` commands.
- More Sound Config and Celeritas Extra are translated.
- The button that picks the sound output device stands next to Subtitles. The Done button is on the screen again.
- The Celeritas Extra settings button moved into the row with Done and no longer closes the video settings.
- The space suit has one Ukrainian name everywhere.
- Item names now agree with each other:
  - energy and oxygen storage tiers;
  - the words for advanced, basic, heavy and heavy-duty;
  - heavy plates, the buggy, the terraformer;
  - cables, oxygen tanks, fuel.
- Fixed translation mistakes (bamboo, nickel ore, "64 TNT", typos).
- The instruction book and the advancements use the same names as the game.
- Loading tips: added numbers 36–42.

### ⚙️ Technical

- Cleanroom 0.7.20 (0.7.14 before).
- Updated mods:

  | Mod | Version |
  |---|---|
  | Pulsar | 0.7.7 |
  | TONI's Structure Lib | 1.4.0 |
  | FermiumMixins | 1.0.16 |
  | MixinBooter | 12.7 |
  | Dynamic Surroundings + OreLib | 4.0.1 + 3.6.0.2 |

- Added More Sound Config.
- Nothirium:
  - sections around the camera are built in separate threads;
  - rebuilding a section no longer starts over when the section is marked again.
- Dynamic light updates about 60 times a second, so a torch in the hand shines smoothly and doesn't flicker.
- The server checks the Cleanroom version when you join. An outdated client is told how to update.
