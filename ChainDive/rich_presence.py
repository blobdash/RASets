from pycheevos.core.condition import ConditionList
from pycheevos.core.helpers import add_source, measured
from pycheevos.models.rich_presence import *

from memory import Memory
from logic import *

def render(conditions: ConditionList):
    return "_".join([cond.render() for cond in conditions])

class ChainDiveRichPresence(RichPresence):
    def __init__(self):
        super().__init__()
        self.game_id = 27503

    def generate(self):
        self.add_format('Frames', 'FRAMES')
        self.add_lookup('Stage', {
            0x00: "Turba Occupied Zone",
            0x01: "Nayarseri City",
            0x02: "Legacy of the Exceeders",
            0x03: "Giant Observatory",
            0x04: "Jedda's Laboratory",
            0x05: "Underground Science City",
            0x06: "Ragnarok Ruins",
            0x07: "Elm Air Transport Flight",
            0x08: "Ruins of Sur",
            0x09: "Collapsing Ruins of Sur",
            0x0a: "Antimatter Storage",
            0x0b: "Omega Base",
            0x0c: "Snowbound Agora Valley",
            0x0d: "Agora Valley Rift",
            0x0e: "Mount Atna Comm Tower",
            0x0f: "Skies over Atna City",
            0x10: "Erupting Elzrem",
            0x11: "Inside Elzrem",
            0x12: "Egg of the Gods",
            0x13: "Training",
            0x14: "Turba Occupied Zone (Time Attack)",
            0x15: "Ruins of Sur (Time Attack)",
            0x16: "Collapsing Ruins of Sur (Time Attack)",
            0x17: "Antimatter Storage (Time Attack)",
            0x18: "Erupting Elzrem (Time Attack)",
            0x19: "Turba Occupied Zone (Combo Attack)",
            0x1a: "Mount Atna Comm Tower (Combo Attack)",
            0x1b: "Egg of the Gods (Combo Attack)"
        })
        self.add_lookup("MenuState", {
            0x002fe270: "In the Main Menu",
            0x002fe280: "Changing some options",
            0x002fe2c0: "Looking for the extra modes",
            0x002fe2d0: "Looking for some training",
            0x002fe2b0: "Saving the game",
            0x002fe300: "Selecting a level in Time Attack",
            0x002fe310: "Selecting a level in Combo Attack"
        })
        # NB : FMVs are checking by looking up the 4 first ASCII characters. Toolkit limitation, yada yada. No collision in this case (apart from tutorials)
        self.add_lookup("FMV", {
            # ALVNCHMV (Developper Logo)
            '0x'+"ALVN".encode()[::-1].hex(): "Title Movie",
            # OPEN (Opening FMV)
            '0x'+"OPEN".encode()[::-1].hex(): "Opening Movie",
            # DIGEST03/DIGEST04 (Demo movies)
            '0x'+"DIGE".encode()[::-1].hex(): "Title Movie",
            # TUA01/TUA02 (Tutorial Movies)
            '0x'+"TUA0".encode()[::-1].hex(): "Tutorial",
            # ENDING (Ending Cutscene)
            '0x'+"ENDI".encode()[::-1].hex(): "Ending Movie",
            # STAFF (Staff Roll)
            '0x'+"STAF".encode()[::-1].hex(): "Staff Credits",
            # HFOLDER1 (Not a movie, FLD pack for sony boot logo)
            '0x'+"HFOL".encode()[::-1].hex(): "Title Movie"
        })
        self.add_lookup("Rank", {
            0x00: "S",
            0x01: "A",
            0x02: "B",
            0x03: "C",
            0x04: "D",
            0x05: "E"
        })
        
        # evaluation order
        # check FMV >
        self.add_display(Memory.FMV_PLAYING == 0x01, f"Watching the @FMV({dword(Memory.LAST_LOADED_PACK)})")
        # check for Title Screen with Flow Controller >
        self.add_display(Memory.MENU_FLOW_CONTROLLER <= 0x04, f"In the title screen")
        # check for menu ID >
        self.add_display(
            group(Memory.MENU_STATE >= 0x002fe270, Memory.MENU_STATE <= 0x002fe310, Memory.MENU_FLOW_CONTROLLER != 0x0c),
            f"@MenuState({Memory.MENU_STATE})"
        )
        # end screen specific menu
        self.add_display(Memory.MENU_STATE == 0x002fe350,
            f"Cleared @Stage({Memory.CURRENT_STAGE_ID}) • @Rank({Memory.TOTAL_RANK_ON_END_SCREEN}) Rank • @Frames({Memory.GAME_TIMER}) • Max Combo @Number({measured(Memory.MAX_COMBO_REACHED - 1)})x"
        )
        # TA end screen
        self.add_display(group(
                Memory.MENU_STATE == 0x002fe330,
                Memory.MENU_FLOW_CONTROLLER == 0x06
            ),
            f"Cleared @Stage({Memory.CURRENT_STAGE_ID}) • @Frames({Memory.GAME_TIMER})"
        )
        # CA end screen
        self.add_display(group(
                Memory.MENU_STATE == 0x002fe340,
                Memory.MENU_FLOW_CONTROLLER == 0x06
            ),
            f"Cleared @Stage({Memory.CURRENT_STAGE_ID}) • Max Combo @Number({measured(Memory.MAX_COMBO_REACHED - 1)})x"
        )
        # ingame (menuID = 0x0) >
        self.add_display(group(
                (Memory.MENU_STATE == 0x00) |
                (Memory.MENU_STATE == 0x002fe300) | # Time Attack Ingame
                (Memory.MENU_STATE == 0x002fe330) | # Time Attack Result Screen (lingers on retry)
                (Memory.MENU_STATE == 0x002fe310) | # Combo Attack Ingame
                (Memory.MENU_STATE == 0x002fe340) # Combo Attack Result Screen (lingers on retry)
            ), 
            f"Shark is in @Stage({Memory.CURRENT_STAGE_ID}) • @Number({Memory.PLAYER_HEALTH})HP • @Number({Memory.CURRENT_COMBO})x")
        # default (undocumented menu ID, not in FMV, not in Title Screen/bootup)
        self.add_display(None, "Playing ChainDive")

if __name__=="__main__":
    rp = ChainDiveRichPresence()
    rp.generate()
    rp.save(rp.game_id, path="output/")

