"""Main game loop, menus, and routing (Core Engine + Integration).

Scene format (content/story.py defines SCENES):
    "scene_id": {
        "title": "Short title",
        "text": "What the player sees.",
        "choices": [
            {
              "text": "Text shown in the menu",
              "next": "scene_id",            # where to go
              "requires_item": "Keycard",    # optional, hides choice
              "requires_flag": "met_guard",  # optional, hides choice
              "give_item": "Keycard",        # optional
              "set_flags": {"met_guard": True},   # optional
              "challenge": "terminal",       # optional, see CHALLENGES
              "on_fail": "scene_id",         # optional, if challenge fails
              "action": some_function,       # optional, f(state) -> scene id or None
            },
        ],
    }
An ending scene has "ending": "Ending Name" and no choices.
"""

from content.story import SCENES
from systems.challenges import terminal_challenge, power_challenge
from security.security import audit, get_choice, save_game, load_game
from engine import state as st

# Challenge name used in story.py -> function(state) -> True/False
CHALLENGES = {
    "terminal": terminal_challenge,
    "power": power_challenge,
}

INSTRUCTIONS = """
HOW TO PLAY
- Read the scene, then type the number of your choice and press Enter.
- Every scene also lets you check your inventory, save, load, or quit.
- Items you find may unlock doors or change how the story ends.
- Some choices only appear once you have the right item or clue.
- If you type something invalid, the game will ask you again.
"""


def choice_available(choice, state):
    """A choice is shown only if its requirements are met."""
    item = choice.get("requires_item")
    if item and not st.has_item(state, item):
        return False
    flag = choice.get("requires_flag")
    if flag and not st.has_flag(state, flag):
        return False
    return True


def resolve_choice(choice, state):
    """Apply a chosen option and return the id of the next scene."""
    current = state["location"]

    if "challenge" in choice:
        challenge = CHALLENGES.get(choice["challenge"])
        if challenge is None:
            print("That challenge is not available yet.")
            audit("CHALLENGE_MISSING", "FAIL - Name=" + choice["challenge"])
            return current
        if not challenge(state):
            return choice.get("on_fail", current)

    if "action" in choice:
        result = choice["action"](state)
        if result:
            return result

    for name, value in choice.get("set_flags", {}).items():
        st.set_flag(state, name, value)

    item = choice.get("give_item")
    if item and st.add_item(state, item):
        print("You picked up: " + item)
        audit("ITEM_ADDED", "Item=" + item)

    return choice.get("next", current)


def show_scene(scene):
    print("\n=== " + scene.get("title", "") + " ===")
    print(scene.get("text", ""))


def show_inventory(state):
    print("\nInventory:")
    if not state["inventory"]:
        print("  (empty)")
    for item in state["inventory"]:
        print("  - " + item)


def try_load():
    """Load a save and validate it. Returns a state dict or None."""
    loaded = load_game()
    if loaded is None:
        return None
    if not st.is_valid_state(loaded, SCENES):
        print("Save file is not valid for this game.")
        audit("LOAD_ATTEMPT", "FAIL - Reason=INVALID_STATE")
        return None
    print("Game loaded.")
    return loaded


def play(state):
    """Run the game from the current state until an ending or quit."""
    extras = ["Check inventory", "Save game", "Load game",
              "Return to main menu"]
    while True:
        scene = SCENES.get(state["location"])
        if scene is None:
            print("Story error: missing scene '" + state["location"] + "'.")
            audit("SCENE_MISSING", "FAIL - Scene=" + state["location"])
            return
        show_scene(scene)

        if "ending" in scene:
            state["ending"] = scene["ending"]
            audit("GAME_END", "Ending=" + scene["ending"])
            print("\nTHE END - " + scene["ending"])
            return

        choices = [c for c in scene.get("choices", [])
                   if choice_available(c, state)]
        print("\nWhat would you like to do?")
        for number, choice in enumerate(choices, 1):
            print(str(number) + ". " + choice["text"])
        count = len(choices)
        for number, label in enumerate(extras, count + 1):
            print(str(number) + ". " + label)

        pick = get_choice(1, count + len(extras))
        if pick <= count:
            chosen = choices[pick - 1]
            audit("CHOICE_MADE", "Scene=" + state["location"]
                  + " - Choice=" + chosen["text"])
            state["location"] = resolve_choice(chosen, state)
        elif pick == count + 1:
            show_inventory(state)
        elif pick == count + 2:
            print("Game saved." if save_game(state) else "Save failed.")
        elif pick == count + 3:
            loaded = try_load()
            if loaded is not None:
                state.clear()
                state.update(loaded)  # keep the same dict object
        else:
            audit("QUIT_TO_MENU", "SUCCESS")
            return


def main_menu():
    """Top-level menu: new game, load, instructions, quit."""
    audit("GAME_START", "SUCCESS")
    print("ESCAPE FROM SECTOR 7")
    while True:
        print("\nMAIN MENU")
        print("1. New game")
        print("2. Load game")
        print("3. Instructions")
        print("4. Quit")
        choice = get_choice(1, 4)
        if choice == 1:
            audit("NEW_GAME", "SUCCESS")
            play(st.new_state())
        elif choice == 2:
            loaded = try_load()
            if loaded is not None:
                play(loaded)
        elif choice == 3:
            print(INSTRUCTIONS)
        else:
            audit("GAME_EXIT", "SUCCESS")
            print("Goodbye!")
            return