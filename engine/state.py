"""Shared game state helpers (Core Engine + Integration owns this file).

The state is a plain dict so security/security.py can JSON-save it and
hash-check it without any conversion. Other modules read and change it
through these helpers.
"""

START_SCENE = "start" 


def new_state():
    """Return a fresh game state for a new game."""
    return {
        "location": START_SCENE,
        "inventory": [],
        "flags": {},
        "ending": None,
        # Used by the Challenges module (and checked by load_game):
        "terminal_unlocked": False,
        "power_restored": False,
    }


def add_item(state, item):
    """Add an item once. Returns True if it was newly added."""
    if item in state["inventory"]:
        return False
    state["inventory"].append(item)
    return True


def remove_item(state, item):
    """Remove an item. Returns True if it was in the inventory."""
    if item in state["inventory"]:
        state["inventory"].remove(item)
        return True
    return False


def has_item(state, item):
    return item in state["inventory"]


def set_flag(state, name, value=True):
    """Set a story flag (used for branching and endings)."""
    state["flags"][name] = value


def has_flag(state, name):
    return bool(state["flags"].get(name, False))


def is_valid_state(state, scenes):
    """Check a loaded state has the right shape before the game uses it."""
    if not isinstance(state, dict):
        return False
    checks = [
        state.get("location") in scenes,
        isinstance(state.get("inventory"), list),
        isinstance(state.get("flags"), dict),
        isinstance(state.get("terminal_unlocked"), bool),
        isinstance(state.get("power_restored"), bool),
    ]
    return all(checks)