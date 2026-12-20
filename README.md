# 🌍 2P2R: from Earth to the stars

A Minecraft **1.12.2** modpack on **Cleanroom**: Galacticraft, GalaxySpace, tough survival, progression stages and flights to other stars.
Server: **`46.172.141.160`** (up around the clock). World map: https://akitrex1as.github.io/2p2r-map/

The game and its [encyclopedia](https://akitrex1as.github.io/2p2r-wiki/) are in Ukrainian.

---

## 👋 New to GitHub? Read this

GitHub is where the pack's files are kept. **You don't need to click anything here except the download link below.**
The green "Code" button and the files above it are there for automatic updates, so **don't** download them.

---

## ⬇️ Download

**Send the bot <https://t.me/ddwpfjjipej2bot> the command `/join` and your Minecraft name.**
Once the owner approves, the bot sends you the `2P2R.zip` archive, a link to Prism Launcher and instructions. Your name is then already on the server's whitelist.

> ⚠️ **Don't unpack the archive!** The launcher imports it whole.

---

## 🧰 What you need

- Windows 10/11, **64-bit**
- Memory: the game is given **up to 4 GB** and really uses **about 2 GB**
- **Prism Launcher**: <https://prismlauncher.org/download/>
  You **don't** need to install Java: the launcher downloads the right one (Java 25).

> ⚠️ **Don't add OptiFine.** It is incompatible with the pack's renderer (Nothirium + Pulsar): the game crashes with *Failed compiling chunk*, and player skins turn black. Coloured lighting is already built in.
>
> **Shaders:** switch to the shaders edition of the pack, see [Shaders](https://github.com/Akitrex1as/2p2r-pack/wiki/Shaders). It needs a graphics card with OpenGL 3.3.

---

## 📦 Installation (once)

1. Open Prism Launcher and sign in (**Accounts**, top right).
2. Click **Add Instance**, then **Import** on the left.
3. Click **Browse**, pick the downloaded **`2P2R.zip`**, then **OK**.
4. **2P2R** appears in the list with an Earth icon. Select it and click **Launch**.
5. A small update window opens before the game. Wait until it closes.
   The first launch takes longer: the pack downloads its mods (about 150 MB).

> If the launcher asks about Java, agree to the download.
> If you see **"Updating MultiMC versions"**, click **Continue anyways** (never "Update").

---

## 🎮 Joining the server

1. Your name must match **exactly** what you sent the bot in `/join`, capital letters included. Otherwise the server says "You are not white-listed". Changed your name? Send `/join` again.
2. In the game open **Multiplayer**. The **2P2R** server is already listed: click **Join Server**.
   If it isn't there: **Add Server**, address `46.172.141.160`.

---

## 🔔 Telegram notifications

Open the server's bot, **<https://t.me/ddwpfjjipej2bot>**, and press **Start**.
It tells you when the server starts and warns you before it stops.
**`/status`** shows whether the server is up and who is playing.

---

## 🔄 Updates

Nothing to do. **The pack updates itself** every time you launch the game, which is why the update window appears.
Reinstall the archive only when the server owner says so.
Recent changes: [CHANGELOG.md](CHANGELOG.md).

---

## 👕 Skin

Type **`/skin`** in the chat, drag your skin's PNG file (64×64) into the window and apply it. Every player will see it.
The same window has a button that brings the default skin back.

---

## ❓ If something goes wrong

| What you see | What to do |
|---|---|
| **You are not white-listed** | Your name in the launcher differs from the one you sent the bot. Send `/join` again with the exact name. |
| **DEMO MODE / FML will not run in demo mode** | The account you signed in with does not own Minecraft Java Edition. |
| **Low free memory warning** | Close the browser and other programs. The warning can be turned off in the instance settings, under Memory. |
| **"Updating MultiMC versions"** | Click **Continue anyways**. |
| **The server doesn't respond** | It runs around the clock, so most likely there is a power cut or maintenance. The Telegram bot will tell you when it starts; check now with `/status`. |
| **Black skins or a "Failed compiling chunk" crash** | OptiFine is installed. Delete it from `minecraft/mods` (Prism, right-click 2P2R, **Folder**). |
| The game crashed | Prism, right-click 2P2R, **Folder**, then `minecraft/crash-reports`: send the newest file to the owner. |

---

## 🛠️ Want to improve the pack?

- Found a bug or have an idea? [Write here](https://github.com/Akitrex1as/2p2r-pack/issues/new/choose).
- Want to change a recipe, a text or a setting? Start with [CONTRIBUTING](CONTRIBUTING.md) and the [wiki](https://github.com/Akitrex1as/2p2r-pack/wiki).
- Missiles, the jetpack, ruins and the rest of our own code are in the mod's repository, [2p2rcompat](https://github.com/Akitrex1as/2p2rcompat).
- The licence is [MIT](LICENSE). It does not cover the mods and other people's pictures, which are listed in [CREDITS](CREDITS.md).

---

<sub>Technical note: this repository is the automatic update source in the [packwiz](https://packwiz.infra.link/) format. Mods from CurseForge and Modrinth are not stored here, only links to them.</sub>
