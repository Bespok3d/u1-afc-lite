"""Regression tests for the AFC g-code macro wiring in afc-lite.cfg.

The AFC web panel maps its lane buttons to gcode:
    Load   -> CHANGE_TOOL LANE=E{n}   (load filament)
    Unload -> TOOL_UNLOAD LANE=E{n}   (unload filament)
    Eject  -> LANE_UNLOAD LANE=E{n}   (dock the tool)

Eject docks the tool via PARK_EXTRUDER; Load and Unload only move filament.
"""
import re
from pathlib import Path

import pytest

AFC_CFG = Path(__file__).resolve().parent.parent / "files" / "cfg" / "klipper" / "afc-lite.cfg"


def macro_body(macro_name):
    text = AFC_CFG.read_text()
    pattern = rf"\[gcode_macro {re.escape(macro_name)}\](.*?)(?=\n\[|\Z)"
    match = re.search(pattern, text, re.DOTALL)
    if match is None:
        raise AssertionError(f"macro {macro_name} not found in afc-lite.cfg")
    return match.group(1)


def test_eject_docks_the_tool_without_moving_filament():
    body = macro_body("LANE_UNLOAD")
    assert "PARK_EXTRUDER" in body
    assert "AUTO_FEEDING" not in body


def test_unload_moves_filament_without_docking():
    body = macro_body("TOOL_UNLOAD")
    assert "AUTO_FEEDING" in body
    assert "UNLOAD=1" in body
    assert "PARK_EXTRUDER" not in body


def test_load_moves_filament_without_docking():
    body = macro_body("CHANGE_TOOL")
    assert "AUTO_FEEDING" in body
    assert "LOAD=1" in body
    assert "PARK_EXTRUDER" not in body


def test_eject_differs_from_unload():
    assert macro_body("LANE_UNLOAD") != macro_body("TOOL_UNLOAD")


def test_assigning_a_tool_to_a_lane_leaves_every_other_tool_alone():
    """The U1 feeds 32 logical tools from 4 lanes, so a file with 6 tools puts two of them on a
    lane that already feeds another. Handing the lane's previous tool back to a second lane, which
    this macro used to do, capped a print at four tools."""
    body = macro_body("SET_MAP")
    assert body.count("SET_PRINT_EXTRUDER_MAP") == 1
    assert "extruder_map_table" not in body


@pytest.mark.parametrize(("macro_name", "plugin_command"), [
    ("SET_MATERIAL", "AFC_SET_LANE_MATERIAL"),
    ("SET_VENDOR", "AFC_SET_LANE_VENDOR"),
])
def test_set_material_and_vendor_hand_every_argument_to_the_plugin(macro_name, plugin_command):
    """The macros wrote to the printer without FORCE, which a lane read off a tag refuses."""
    body = macro_body(macro_name)
    assert f"{plugin_command} {{rawparams}}" in body
    assert "SET_PRINT_FILAMENT_CONFIG" not in body


def test_set_weight_from_a_spool_clear_raises_no_error():
    """Fluidd sends SET_WEIGHT on every spool clear, and the macro answered it with an error."""
    assert macro_body("SET_WEIGHT").split("gcode:", 1)[1].strip() == ""


def test_set_color_hands_every_argument_to_the_plugins_command():
    """The macro sent one colour straight to the printer, which flattened a multi-colour reel.
    AFC.py checks the colours and sends all of them."""
    body = macro_body("SET_COLOR")
    assert "AFC_SET_LANE_COLOR {rawparams}" in body
    assert "SET_PRINT_FILAMENT_CONFIG" not in body
