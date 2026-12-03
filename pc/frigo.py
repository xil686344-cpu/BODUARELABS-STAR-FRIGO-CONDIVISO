"""Shared fridge: boxes, expiry alerts, take/consume. Offline CLI."""
import argparse
import json
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))
from store import Store
from inventory import Inventory

DB = os.path.join(os.path.dirname(__file__), "..", "frigo-condiviso.json")
SEED = os.path.join(os.path.dirname(__file__), "..", "app", "data.json")


def load_inv():
    store = Store(DB)
    raw = store.load(None)
    if not raw:
        inv = Inventory()
        with open(SEED, encoding="utf-8") as f:
            seed = json.load(f)
        for it in seed.get("seed", []):
            inv.add(it["id"], it["name"], it.get("qty", ""),
                    it.get("expiry"), it.get("owner", ""), it.get("box", ""))
        return inv, store
    return Inventory.from_json(raw), store


def save_inv(inv, store):
    store.data = inv.to_json()
    store.save()


def main(argv=None):
    ap = argparse.ArgumentParser(prog="frigo")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p_add = sub.add_parser("add")
    p_add.add_argument("id")
    p_add.add_argument("name")
    p_add.add_argument("--qty", default="")
    p_add.add_argument("--expiry", default=None)
    p_add.add_argument("--box", default="casa")
    sub.add_parser("list")
    p_exp = sub.add_parser("expiring")
    p_exp.add_argument("--days", type=int, default=3)
    p_take = sub.add_parser("take")
    p_take.add_argument("id")
    args = ap.parse_args(argv)
    inv, store = load_inv()
    if args.cmd == "add":
        inv.add(args.id, args.name, args.qty, args.expiry, box=args.box)
        save_inv(inv, store)
        print(f"aggiunto {args.id}")
    elif args.cmd == "list":
        for it in inv.items.values():
            print(f"{it['id']}\t{it['name']}\t{it['qty']}\t{it['expiry'] or '-'}\t{it['box']}")
    elif args.cmd == "expiring":
        for it in inv.expiring_within(args.days):
            print(f"{it['id']}\t{it['name']}\tscade {it['expiry']}")
    elif args.cmd == "take":
        print("preso" if inv.consume(args.id) else "non trovato")
        save_inv(inv, store)


if __name__ == "__main__":
    main()
