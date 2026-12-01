# Changelog

## 0.1.15-pre

- AFC Lite is now U1 Tools. Updating takes AFC Lite off your printer and puts U1 Tools on in its
  place. What each lane holds is kept: colour, material, brand and spool.
- The move never happens while the printer is printing.

## 0.1.14

- Each lane now shows the tools the printer really feeds from it, whoever started the print: the
  printer screen, a slicer, a browser or the cloud. Before, a print started anywhere but the browser
  dialog showed T0 on the first lane, T1 on the second and so on, even when the printer fed T0 from
  another lane.
- A lane the print does not use shows no tool, and between prints no lane shows a tool. Before, an
  idle printer showed T0 to T3 on the four lanes, a map no print had asked for.
- After a print fails, the lanes no longer keep showing that print's tools.
- During a print, a lane the print does not use no longer shows the spool picked for a tool
  another lane feeds.
- A lane with a multi-colour reel now reports all its colours, not only the first one.
- Setting a lane's colours can now keep all the colours of a multi-colour reel, up to five, not
  just one. Picking a colour for a lane now also works on a lane whose reel the printer
  read off a Snapmaker tag; before, the printer refused it. A wrong colour now gets a clear
  message and leaves the lane as it was.
- Clearing a lane's spool in Fluidd or Mainsail no longer turns a multi-colour reel into its
  first colour.
- Picking a material or a brand for a lane now also works on a lane whose reel the printer
  read off a Snapmaker tag; before, the printer refused it. Setting a brand now really
  changes it; before, the printer ignored it.
- Clearing a lane's spool in Fluidd no longer wipes the reel's sub-type, such as Matte or Silk.
- Clearing a lane's spool in Fluidd no longer ends with the error "SET_WEIGHT is not supported".
  `SET_WEIGHT` is now accepted and does nothing: the U1 weighs no lane, and Spoolman holds a
  spool's weight.
- Clearing or ejecting a lane's spool in Fluidd or Mainsail now takes the spool off the lane.
  Before, the printer refused the empty spool id, kept the old spool and skipped the rest of
  the clear.
- Setting a brand on a lane with no material now says so and changes nothing; set the
  material first.
- Setting a lane's material with no material given, or with NONE, now says so and changes
  nothing; before, a missing one became PLA. The same goes for a brand; before, a missing one
  or NONE wiped the lane's brand.
- A material, sub-type or brand that the printer would get cut short or changed is now refused
  with a message, and nothing changes. That is one holding ' # * ; \ or a line break, or one
  typed with a quote mark Klipper drops, like Jayo's without quotes around it.
- When a lane already holds such a value, from its tag or the screen, the message now says
  how to fix it: the command to send for that lane, or change it on the printer screen, or read
  the reel's tag again. A lane holding a bad brand and no material, or also a bad material or
  sub-type, can only be fixed those last two ways, and the message names only those.

## 0.1.13

- AFC Lite now installs the RFID Spool Reader alongside it. AFC Lite tells the printer what filament
  a lane holds, and stock the printer answers that by throwing the lane's pressure advance away and
  using its own material table value instead, mid print included. The reader plugin carries the fix
  for that, so the two now travel together and a tuned lane keeps its number.

## 0.1.12

- A lane now carries the full filament name the printer read off the reel, brand, material and
  sub-type, with no Spoolman and no Spoolman plugin installed at all. Before, a lane showed a name
  only when the Spoolman plugin put one there, so on a printer without it the card said nothing
  more than the material.
- A lane linked to a Spoolman spool still shows that spool's name, because Spoolman knows more
  about a roll than the tag does.
- The lane's spool picker lists what Spoolman has now, so a spool you added a minute ago is in it
  without reloading the page. That one arrives with the Bespok3d Fluidd or Mainsail plugin, which is
  what draws the picker.
- A lane with no filament in it stays unnamed, and so does a reel whose tag does not say what
  material it is.
- Three buttons in the panel header, next to the unit name: clear all spools, detect spools, clear
  active. They fix what the printer thinks is loaded without typing gcode into the console. Clear all
  spools asks before it forgets every lane.
- A bar of three buttons under every lane: add a spool, write the tag onto a spool, link the tag to a
  spool. Add makes a new Spoolman spool out of the tag on the lane and puts it on the lane; the other
  two ask you to pick a spool from the list your web interface already shows, then write the tag's
  data onto it or tie the tag to it. Add greys out on a lane whose spool Spoolman already has.
- The bar opens itself on a lane whose spool Spoolman does not know, which is when there is something
  to do, and sits collapsed as a thin strip otherwise. Click the strip to open or close it; the arrow
  on it points the way the bar will move.
- Adding a spool tells you when the new spool has no weight in Spoolman, and asks you to open that
  filament in Spoolman and give it one. Without a weight nothing can track what is left on the reel.
- The store page shows all of this, button by button, with pictures of each step.
- The buttons need the Bespok3d Fluidd or Mainsail plugin, which draws them, and the Bespok3d
  Spoolman plugin, whose commands they send. Without those the panel looks exactly as it did.
- A lane no longer claims to hold 1000 g. The printer cannot weigh a lane, so every card showed a
  full roll whatever was actually on it; now the card shows no weight at all. A lane on a Spoolman
  spool still shows how much Spoolman says is left.

## 0.1.11

- Hitting "clear all spools" in Spoolman now empties the AFC panel too. Before, it cleared Spoolman
  and the printer, but every lane on the AFC panel kept showing the roll that was in it, brand and
  name included, even after a refresh.
- A lane holding a spool the printer cannot identify now shows as having no spool, instead of
  keeping the last roll it knew.
- Both need the Spoolman plugin 0.1.34 or newer: that is what tells the lane it is empty. Taking a
  spool off a lane worked before and still does.

## 0.1.10

- New, off by default: the printer can hold a print and ask which lane feeds each tool before it
  runs, showing the question in Fluidd or Mainsail. It covers a print sent straight from the slicer
  with "start printing after upload", which never touches a browser and until now could only be
  mapped from the printer's own screen. One setting: whether to ask.
- The print is held before it starts rather than started and then paused, because the printer
  refuses to set the filament map on a print that has begun. The map is made while the printer is
  still idle, and the print then runs with it.
- A held print never starts by itself. It waits for an answer as long as it takes, because a print
  that starts with the wrong lanes is a ruined plate. Dismissing the question drops the print;
  `AFC_TOOLMAP_CANCEL` does the same from the console.
- Prints started from the printer's own screen are untouched, and so is `PRINT_START`: the screen
  asks for the map itself.
- Also new, also off by default: once you have said which lane feeds each tool, the printer can load
  the lanes that print needs and have none before it runs, with its own loader, instead of stopping
  on a filament error. A print started from the printer's screen has always done this; one started
  from a browser or the slicer never did. A lane that already has filament, and a lane with no spool
  in its feeder, are both left alone.
- A lane now reports every tool it feeds, and only the tools the file actually uses. The U1 feeds 32
  logical tools from its 4 lanes, so a file with more tools than lanes puts several of them on one
  lane; a lane you have moved every tool off now shows as feeding nothing.
- Needs the matching Bespok3d Fluidd 0.1.5 or Mainsail 0.1.6 plugin: that is what opens the question
  and what tells the printer how many tools the file uses. Without one the printer never asks, and
  each lane reports its own tool as before.

## 0.1.9

- Doc only, nothing about how the plugin works has changed. The page now separates what the screen
  does from what the slicer does with each lane's filament: the screen shows it exactly, while the
  slicer's Sync Filament Information only matches filaments it ships itself and falls back to
  `Generic <material>` for everything else. That is the slicer's own behaviour, covered in full by the
  Spoolman Bridge doc under "Limits worth knowing about".

## 0.1.8

- Licensing only, nothing about how the plugin works has changed. The files it installs that came
  from other projects now carry those projects' own licence notices, plus a line recording what
  Bespok3d changed in them and when.

## 0.1.7

- Dropped the local Spoolman shim (`local_spoolman.py`) and the synthetic per-lane spool id
  (`9,000,000 + index`). It was the 0.1.3 way to show a screen-picked filament's name before the
  panel could read a lane name field; it was never wired into the install and only shipped as dead
  weight in the package. Both vendored frontends (fluidd 1.37.2, mainsail 2.18.0) now read
  `lane.filament_name`, which the Spoolman bridge already pushes (0.1.6), so the shim and its
  dangling id are gone. Real spool-id resolution (direct `SET_SPOOL_ID`, RFID tag, mapped-tool
  macro pick) is unchanged; a loaded lane with no real source now resolves to no id instead of an
  id that resolved to nothing.

## 0.1.6

- Lanes can now carry a resolved vendor+name display label (`filament_name`), set by the
  Spoolman bridge via the new `SET_LANE_FILAMENT_NAME EXTRUDER=<n> NAME_B64=<base64>` command
  (addressed by extruder index; the name is base64-encoded so it survives Klipper's gcode
  parser). The field is emitted only when enriched, so the panel keeps falling back to its own
  `spool.filament.name` when no bridge is present (default display preserved).

## 0.1.5

- Each lane now reports a `mounted` boolean in its status, read from that lane's own
  park detector (ACTIVATE = mounted on the carrier). The AFC panel uses it to auto-detect
  toolchanger mode per lane, so Eject enables for the mounted lane without depending on the
  global `current_lane` name match. Buffer-fed setups (no park detector) omit the field and
  keep the original tool-loaded gating.

## 0.1.4

- Eject greys out unless the lane's tool is mounted on the carrier. `AFC.current_lane`
  now reports the extruder whose park detector reads ACTIVATE (mounted) and None
  when every tool is parked, so a parked lane's Eject is correctly disabled. Falls
  back to the live extruder on setups without park detectors.

## 0.1.3

- Clear button roles in the AFC panel: Load loads filament, Unload unloads
  filament, and Eject docks (parks) the tool. Eject calls the per-tool
  PARK_EXTRUDER command, and the Mainsail panel is patched (in the mainsail
  plugin) so Eject is enabled only when that lane's tool is mounted on the
  carrier, regardless of filament. Load and Unload no longer move the toolhead.
- Lanes report a Spoolman spool id (direct SET_SPOOL_ID, RFID tag, the spool
  picked for the lane's tool in the Spoolman panel, or a synthetic per-lane id),
  so the AFC panel shows each filament's name even for a spool selected by hand
  with no RFID.
- Experimental: installed on a U1, not exercised with a real AFC unit.

## 0.1.0

- First release. Ports the extended-firmware AFC Lite multi-material control
  (Box Turtle style) to stock firmware as drop-in Klipper extras plus config.
- Experimental: installed on a U1, not exercised with a real AFC unit.
