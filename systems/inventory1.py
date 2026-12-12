from engine import state as st
from security.security import audit

ITEMS = {
    "Medkit": "Restores health or can be traded to Guard Marcus for the Keycard.",
    "Keycard": "Unlocks the loading bay door for the Loading Bay Escape.",
    "Wrench": "Heavy tool that can lift the shelf pinning Dr. Chen.",
    "Code Note": "Contains a clue for unlocking the terminal in the Server Room.",
    "Fuse": "Replacement fuse needed to power up the breaker panel in the Maintenance Area.",
}


def describe_item(item_name):
    return ITEMS.get(item_name, "Facility item.")


def use_medkit(state):
    if not st.has_item(state, "Medkit"):
        print("You don't have a Medkit.")
        return None
    if "hp" in state and isinstance(state["hp"], int):
        state["hp"] = min(100, state["hp"] + 30)
        print(f"You used a Medkit. HP is now {state['hp']}.")
    else:
        print("You used a Medkit and feel steadier.")
    st.remove_item(state, "Medkit")
    audit("ITEM_USE", "Medkit")
    return None


def use_wrench(state):
    if not st.has_item(state, "Wrench"):
        print("You don't have a Wrench.")
        return None
    if state.get("location") == "research_lab" and not st.has_flag(state, "freed_chen"):
        st.set_flag(state, "freed_chen", True)
        if st.add_item(state, "Code Note"):
            print("You lifted the shelf with the Wrench! Dr. Chen hands you: Code Note")
        audit("ITEM_USE", "Wrench - Freed Dr. Chen")
    else:
        print("You grip the Wrench, though there's nothing here that needs prying right now.")
    return None


def use_code_note(state):
    if not st.has_item(state, "Code Note"):
        print("You don't have a Code Note.")
        return None
    print("Code Note: A scribbled hint points to the terminal access sequence.")
    st.set_flag(state, "read_code_note", True)
    audit("ITEM_USE", "Code Note")
    return None


def use_fuse(state):
    if not st.has_item(state, "Fuse"):
        print("You don't have a Fuse.")
        return None
    st.set_flag(state, "fuse_inserted", True)
    print("You slot the Fuse into the breaker panel. It's ready to operate.")
    audit("ITEM_USE", "Fuse")
    return None
