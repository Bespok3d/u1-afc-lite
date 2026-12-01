# AFC Lite (Automated Filament Changer)

AFC Lite is now U1 Tools. Installing AFC Lite installs U1 Tools, which carries everything AFC Lite
did: four-lane filament tracking and the tool-change macros for the Snapmaker U1's four toolheads.

## Moving a printer over

A printer that has AFC Lite 0.1.14 or older gets a notice in Bespok3d: AFC Lite has to be moved
over before it can keep it up to date. **Move it over** takes AFC Lite off the printer and puts
U1 Tools on in its place.

What each lane holds is kept: colour, material, brand and spool. The printer keeps those itself,
not AFC Lite, so nothing has to be set again.

The move never runs while the printer is printing: the printer refuses it until the print is over.

It needs the Bespok3d daemon 0.16.0 or newer on the printer; on an older one the notice asks to
update the daemon first.

## Notes

- Snapmaker U1 only.
- Everything about the lanes, the macros and the settings is in the U1 Tools documentation.
