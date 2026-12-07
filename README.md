# Kestrel Zone

A military extraction shooter made in Python played over SSH

# The Kestrel Zone

A section of coastline that used to be a busy shipping region. When a ceasefire between 2 states collapsed, the area has been declared a demilitarised zone. Nobody actually left and now it's became a grey area that no one will admit to controlling.

At the centre of the zone is Port 22, an old naval + cargo port. Half-unloaded ships have been left abandoned after evacuations were ordered, so the dock is still full of equipment, weapons and valuables ready to be taken by whoever can get to them first

You play as a member of **Talon Group**, a private military company who bought "salvage rights" to Port 22 through a shell company. You've been hired as a freelance operator to recover whatever you can find. Just because you work for the same company doesn't mean you have to team up with other operators though...

A militia comprised of locals who refused to leave still roam the port, while they aren't well-armed, they are everywhere and will shoot outsiders on sight. An army unit known as Unit 9 was also sent to secure the port, they hold the central parts of the dock and will shoot ANYBODY they see.

Get in, grab what you can and get out.

## Roadmap

### Engine
- [x] SSH server with asyncssh
- [x] Fullscreen terminal UI (alt screen, hidden cursor)
- [x] Three-pane layout that handles resizing
- [x] "Terminal too small" screen
- [x] Map loading from text files
- [x] Player movement and collision
- [x] Camera that follows the player
- [ ] Colour support
- [ ] Diff rendering
- [ ] Mouse support

### Vision
- [ ] Vision radius
- [ ] Line of sight, walls and containers block view
- [ ] Only show enemies and loot that are in sight

### Port 22
- [ ] Full-size Port 22 map
- [ ] Different Map Zones: docks, warehouses, town edge, coast road, outskirts
- [ ] Extraction points (heli pad, pier)

### Raids
- [ ] 1 second game tick (maybe changed in the future depending on how it feels)
- [ ] Raid timer
- [ ] Looting crates and containers
- [ ] Inventory and weight limit
- [ ] Extraction

### Combat
- [ ] Shooting with hit chance
- [ ] Cover and suppression
- [ ] Militia AI
- [ ] Unit 9 AI
- [ ] Health, armour and meds
- [ ] Noise system

### Home Base
- [ ] Stash
- [ ] Loadout
- [ ] Talon store
- [ ] Base upgrades
- [ ] Contracts

### Multiplayer
- [ ] Multiple operators in the same raid
- [ ] Player market
- [ ] Leaderboards

### Website
- [ ] kestrelzone.xyz with how to play, map and live stats