import os
import sys
sys.path.insert(0, os.path.dirname(__file__))
from inventory import Inventory


def test_seed_like_expiry():
    inv = Inventory()
    inv.add("latte-1", "Latte", qty="1 L", expiry="2026-12-06", box="casa")
    inv.add("yogurt-2", "Yogurt", expiry="2026-12-04", box="ufficio")
    soon = [i["id"] for i in inv.expiring_within(3, today="2026-12-03")]
    assert soon == ["yogurt-2"]


def test_take_consumes():
    inv = Inventory()
    inv.add("x", "X", box="casa")
    assert inv.consume("x") is True
    assert inv.consume("x") is False


def test_move_box():
    inv = Inventory()
    inv.add("x", "X", box="casa")
    inv.move_box("x", "ufficio")
    assert inv.items["x"]["box"] == "ufficio"
