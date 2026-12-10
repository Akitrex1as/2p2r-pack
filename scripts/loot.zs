import loottweaker.LootTweaker;

// Filled Plasma Cell is disabled in recipes.zs, so treasure chests must not hand it out
LootTweaker.getTable("galaxyspace:dungeon_tier_4").getPool("dungeon_tier_4").removeEntry("plasma_cell");
LootTweaker.getTable("galaxyspace:dungeon_tier_5").getPool("dungeon_tier_5").removeEntry("plasma_cell");

// Boss dungeon chests prepare the next leg of the route (planet_roles.zs):
// tier 4 chests (the boss that opens the tier 4 rocket) -> Jupiter: radiation tablets and the titanium plates of oxygen tanks
// tier 5 chests (the boss that opens the tier 5 rocket) -> Saturn: blank schematics for the rocket licence and dolomite meal, which goes with Callisto stone into the T5 plate
val tier4 = LootTweaker.getTable("galaxyspace:dungeon_tier_4").getPool("dungeon_tier_4");
tier4.addItemEntry(<galaxyspace:gs_basic:9> * 2, 8, "p2r_antiradiation");
tier4.addItemEntry(<galacticraftplanets:item_basic_asteroids:6> * 2, 6, "p2r_titanium_plates");
val tier5 = LootTweaker.getTable("galaxyspace:dungeon_tier_5").getPool("dungeon_tier_5");
tier5.addItemEntry(<galaxyspace:gs_basic:14>, 6, "p2r_blank_schematic");
tier5.addItemEntry(<galaxyspace:gs_basic:4> * 4, 6, "p2r_dolomite_meal");

// Future MC adds these, but nothing gives them in survival (no recipe, no loot): put them where the newer game has them.
// Trident: the vault of the rebuilt ocean monument (Better Monuments), as rare as its enchanted sword.
LootTweaker.getTable("bettermonuments:chests/monument_vault").getPool("pool2").addItemEntry(<futuremc:trident>, 1, "p2r_trident");
// Nautilus shell: fishing treasure, like 1.13.
LootTweaker.getTable("minecraft:gameplay/fishing/treasure").getPool("main").addItemEntry(<futuremc:nautilus_shell>, 1, "p2r_nautilus_shell");
// "otherside" disc: rare in dungeons and stronghold corridors, like 1.18.
LootTweaker.getTable("minecraft:chests/simple_dungeon").getPool("main").addItemEntry(<futuremc:record_otherside>, 2, "p2r_record_otherside");
LootTweaker.getTable("minecraft:chests/stronghold_corridor").getPool("main").addItemEntry(<futuremc:record_otherside>, 1, "p2r_record_otherside");
// Orientation module schematic (2P2Rcompat): only End cities have it, as rare as a diamond (weight 5 of ~90, 2-6 rolls: about one chest in five).
// It unlocks a NASA Workbench page that assembles the module; the module has no crafting-table recipe, so JEI gets a note.
LootTweaker.getTable("minecraft:chests/end_city_treasure").getPool("main").addItemEntry(<2p2rcompat:schematic_orientation>, 5, "p2r_schematic_orientation");
mods.jei.JEI.addDescription(<2p2rcompat:orientation_module>, "p2rcompat.jei.orientation_module");
mods.jei.JEI.addDescription(<2p2rcompat:schematic_orientation>, "p2rcompat.jei.schematic_orientation");
// Combat missile schematic (2P2Rcompat): Moon dungeon chests, weight 1 of ~119 with 5-8 rolls: about one chest in twenty,
// one dungeon in six or seven (a dungeon has 2-4 chests). Rarer than Galacticraft's own schematics (the boss chest gives
// one of three, each in a third of dungeons), as the missile changes more.
LootTweaker.getTable("galacticraftcore:dungeon_tier_1").getPool("dungeon_tier_1").addItemEntry(<2p2rcompat:schematic_missile>, 1, "p2r_schematic_missile");
mods.jei.JEI.addDescription(<2p2rcompat:missile:*>, "p2rcompat.jei.missile");
mods.jei.JEI.addDescription(<2p2rcompat:schematic_missile>, "p2rcompat.jei.schematic_missile");
mods.jei.JEI.addDescription(<galacticraftplanets:laser_turret>, "p2rcompat.jei.missile_defence");
mods.jei.JEI.addDescription(<galacticraftcore:view_screen>, "p2rcompat.jei.missile_defence");
mods.jei.JEI.addDescription(<galacticraftcore:dishbase>, "p2rcompat.jei.missile_defence");
