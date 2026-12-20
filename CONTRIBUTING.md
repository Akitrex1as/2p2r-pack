# How to help the pack

You don't have to write code. The easiest way is to open an [issue](https://github.com/Akitrex1as/2p2r-pack/issues/new/choose) with a bug or an idea, in English or Ukrainian.

To change a recipe, a text, a setting or an advancement yourself:

1. Fork the repository and edit the file. The [wiki](https://github.com/Akitrex1as/2p2r-pack/wiki) explains where things are.
2. Check the change in the game, in a copy of the 2P2R instance.
3. Run `python tools/refresh.py`. It updates the checksums in `index.toml` and `pack.toml`.
4. Open a pull request: what changed, why, and how you checked it.

Editing on the GitHub website and can't run the script? Say so, and the owner will update the checksums. Until then the check is red, which is fine.

## Rules

- One change, one pull request.
- A merged change reaches every player at once, so check first and open the pull request after.
- Mod files (`.jar`) are not added here, only links. Suggest a new mod in an issue first.
- The pack must run well with 4 GB of memory.
- In-game texts are in Ukrainian, with item names exactly as they appear in the game.
- Your change is released under the [MIT](LICENSE) licence, like the whole pack. Add other people's pictures and texts only with their permission, and list them in [CREDITS](CREDITS.md).

Missiles, the jetpack, ruins, fixes for other mods and translations of their texts live in a separate repository, [2p2rcompat](https://github.com/Akitrex1as/2p2rcompat).
