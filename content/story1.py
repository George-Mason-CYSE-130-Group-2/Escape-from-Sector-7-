from content.npcs import (
    talk_to_chen,
    talk_to_dale,
    talk_to_marcus,
    talk_to_rosa,
    talk_to_sector,
)
from systems.inventory import (
    use_code_note,
    use_fuse,
    use_medkit,
    use_wrench,
)

SCENES = {
    "lockdown": {
        "title": "Lockdown Hallway",
        "text": (
            "The Sector 7 lockdown alarm loops over red emergency lights. "
            "Three paths branch ahead: the Offices, the Server Room, and the Research Lab."
        ),
        "choices": [
            {"text": "Head to the Offices", "next": "offices"},
            {"text": "Head to the Server Room", "next": "server_room"},
            {"text": "Head to the Research Lab", "next": "research_lab"},
        ],
    },
    "offices": {
        "title": "Offices",
        "text": (
            "Scattered files cover the office floor. Janitor Rosa and Guard Marcus "
            "are here, and a heavy door leads toward the Loading Bay."
        ),
        "choices": [
            {"text": "Talk to Janitor Rosa", "next": "offices", "action": talk_to_rosa},
            {"text": "Talk to Guard Marcus", "next": "offices", "action": talk_to_marcus},
            {
                "text": "Use Medkit",
                "next": "offices",
                "requires_item": "Medkit",
                "action": use_medkit,
            },
            {
                "text": "Unlock the Loading Bay door with the Keycard",
                "next": "ending_loading_bay",
                "requires_item": "Keycard",
            },
            {"text": "Return to Lockdown Hallway", "next": "lockdown"},
        ],
    },
    "server_room": {
        "title": "Server Room",
        "text": (
            "Cooling fans roar across tall server racks. SECTOR, the facility AI, "
            "flickers on a console beside a locked terminal leading to the Control Room."
        ),
        "choices": [
            {"text": "Talk to SECTOR", "next": "server_room", "action": talk_to_sector},
            {
                "text": "Check Code Note for password clue",
                "next": "server_room",
                "requires_item": "Code Note",
                "action": use_code_note,
            },
            {
                "text": "Attempt the terminal login",
                "next": "control_room",
                "on_fail": "server_room",
                "challenge": "terminal",
            },
            {"text": "Return to Lockdown Hallway", "next": "lockdown"},
        ],
    },
    "control_room": {
        "title": "Control Room",
        "text": (
            "With the terminal unlocked, security feeds line the wall. An active "
            "alarm zone stands between you and the checkpoint."
        ),
        "choices": [
            {
                "text": "Disable the alarm zone and head to the Checkpoint",
                "next": "ending_checkpoint",
                "set_flags": {"alarm_disabled": True},
            },
            {"text": "Return to Server Room", "next": "server_room"},
        ],
    },
    "research_lab": {
        "title": "Research Lab",
        "text": (
            "Glassware litters the lab floor, and Dr. Chen is pinned beneath a heavy "
            "shelf. A passage leads onward to the Maintenance Area."
        ),
        "choices": [
            {"text": "Talk to Dr. Chen", "next": "research_lab", "action": talk_to_chen},
            {
                "text": "Use Wrench to lift the shelf",
                "next": "research_lab",
                "requires_item": "Wrench",
                "action": use_wrench,
            },
            {"text": "Go to the Maintenance Area", "next": "maintenance_area"},
            {"text": "Return to Lockdown Hallway", "next": "lockdown"},
        ],
    },
    "maintenance_area": {
        "title": "Maintenance Area",
        "text": (
            "Utility pipes run along the walls. Technician Dale stands beside a dead "
            "breaker panel blocking the tunnel hatch, and a Wrench lies nearby."
        ),
        "choices": [
            {
                "text": "Pick up the Wrench",
                "next": "maintenance_area",
                "give_item": "Wrench",
            },
            {"text": "Talk to Technician Dale", "next": "maintenance_area", "action": talk_to_dale},
            {
                "text": "Insert Fuse into the breaker panel",
                "next": "maintenance_area",
                "requires_item": "Fuse",
                "action": use_fuse,
            },
            {
                "text": "Operate the breaker panel to restore power",
                "next": "ending_maintenance_tunnel",
                "on_fail": "maintenance_area",
                "requires_item": "Fuse",
                "challenge": "power",
            },
            {"text": "Return to Research Lab", "next": "research_lab"},
        ],
    },
    "ending_loading_bay": {
        "title": "Loading Bay Escape",
        "text": (
            "You swipe the Keycard, unseal the loading bay door, and slip out "
            "into the night air."
        ),
        "ending": "Loading Bay Escape",
    },
    "ending_checkpoint": {
        "title": "Checkpoint Escape",
        "text": (
            "You shut down the alarm zone from the Control Room and walk past the "
            "checkpoint to freedom."
        ),
        "ending": "Checkpoint Escape",
    },
    "ending_maintenance_tunnel": {
        "title": "Maintenance Tunnel Escape",
        "text": (
            "Power surges back into the breaker panel, unlatching the tunnel hatch "
            "so you can escape through the maintenance tunnel."
        ),
        "ending": "Maintenance Tunnel Escape",
    },
}
