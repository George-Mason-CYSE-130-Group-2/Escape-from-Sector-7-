from engine import state as st
from security.security import audit


def talk_to_rosa(state):
    print("\nJanitor Rosa: 'Take this Medkit—you might need it, or someone might trade for it.'")
    if st.add_item(state, "Medkit"):
        print("You received: Medkit")
        audit("NPC_TALK", "Rosa - Gave=Medkit")
    else:
        print("Janitor Rosa: 'You already have a Medkit.'")
    return None


def talk_to_marcus(state):
    if st.has_item(state, "Keycard"):
        print("\nGuard Marcus: 'You already got the Keycard. Head for the loading bay door.'")
        return None
    print("\nGuard Marcus: 'I'll hand over the Keycard, but only if you give me a Medkit.'")
    if st.has_item(state, "Medkit"):
        st.remove_item(state, "Medkit")
        st.add_item(state, "Keycard")
        st.set_flag(state, "traded_medkit", True)
        print("You traded your Medkit to Guard Marcus and received: Keycard")
        audit("NPC_TRADE", "Marcus - Traded Medkit for Keycard")
    else:
        print("Guard Marcus refuses. Come back when you have a Medkit.")
        audit("NPC_TRADE", "Marcus - Refused (no Medkit)")
    return None


def talk_to_sector(state):
    print("\nSECTOR: 'The terminal guards the Control Room. Check any code notes you recover.'")
    st.set_flag(state, "met_sector", True)
    audit("NPC_TALK", "SECTOR - Clue given")
    return None


def talk_to_chen(state):
    if st.has_flag(state, "freed_chen"):
        print("\nDr. Chen: 'Thanks again for freeing me. Use that Code Note at the terminal!'")
        return None
    if st.has_item(state, "Wrench"):
        print("\nDr. Chen: 'You have a Wrench! Use it to lift this shelf and I'll give you my Code Note.'")
    else:
        print("\nDr. Chen: 'I'm trapped under this shelf! Find a Wrench to free me and I have a Code Note.'")
    audit("NPC_TALK", "Dr. Chen")
    return None


def talk_to_dale(state):
    print("\nTechnician Dale: 'The breaker panel needs a Fuse before you can restore tunnel power.'")
    if st.add_item(state, "Fuse"):
        print("You received: Fuse")
        audit("NPC_TALK", "Dale - Gave=Fuse")
    else:
        print("Technician Dale: 'You already have a Fuse.'")
    return None
