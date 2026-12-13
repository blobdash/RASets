from pycheevos.core.constants import *
from pycheevos.core.helpers import *
from pycheevos.core.value import MemoryValue
from pycheevos.models.leaderboard import Leaderboard
from types import NoneType

from memory import Memory

class Rank:
    S = 0x00
    A = 0x01
    B = 0x02
    C = 0x03

class Stage:
    STAGEID: int
    SAVEDATA_RANK: MemoryValue

    def __init__(self, STAGEID, SAVEDATA_RANK) -> None:
        self.STAGEID = STAGEID
        self.SAVEDATA_RANK = SAVEDATA_RANK
    
    def cleared(self, minimumRank: int | NoneType = None):
        cond = group(
            end_screen(),
            Memory.CURRENT_STAGE_ID == self.STAGEID
        )
        if minimumRank is not None:
            if minimumRank == Rank.S:
                cond.append(group(
                    delta(self.SAVEDATA_RANK) == 0x03,
                    self.SAVEDATA_RANK == minimumRank,
                    Memory.TOTAL_RANK_ON_END_SCREEN == minimumRank
                ))
            else:
                cond.append(group(
                    delta(self.SAVEDATA_RANK) == 0x03,
                    self.SAVEDATA_RANK <= minimumRank,
                    Memory.TOTAL_RANK_ON_END_SCREEN <= minimumRank
                ))
        return cond

class Stages:
    STAGE_01 = Stage(0x00, Memory.TOTAL_STAGE_1_RANK)
    STAGE_02 = Stage(0x01, Memory.TOTAL_STAGE_2_RANK)
    STAGE_03 = Stage(0x02, Memory.TOTAL_STAGE_3_RANK)
    STAGE_04 = Stage(0x03, Memory.TOTAL_STAGE_4_RANK)
    STAGE_05 = Stage(0x04, Memory.TOTAL_STAGE_5_RANK)
    STAGE_06 = Stage(0x05, Memory.TOTAL_STAGE_6_RANK)
    STAGE_07 = Stage(0x06, Memory.TOTAL_STAGE_7_RANK)
    STAGE_08 = Stage(0x07, Memory.TOTAL_STAGE_8_RANK)
    STAGE_09 = Stage(0x08, Memory.TOTAL_STAGE_9_RANK)
    STAGE_10 = Stage(0x09, Memory.TOTAL_STAGE_10_RANK)
    STAGE_11 = Stage(0x0a, Memory.TOTAL_STAGE_11_RANK)
    STAGE_12 = Stage(0x0b, Memory.TOTAL_STAGE_12_RANK)
    STAGE_13 = Stage(0x0c, Memory.TOTAL_STAGE_13_RANK)
    STAGE_14 = Stage(0x0d, Memory.TOTAL_STAGE_14_RANK)
    STAGE_15 = Stage(0x0e, Memory.TOTAL_STAGE_15_RANK)
    STAGE_16 = Stage(0x0f, Memory.TOTAL_STAGE_16_RANK)
    STAGE_17 = Stage(0x10, Memory.TOTAL_STAGE_17_RANK)
    STAGE_18 = Stage(0x11, Memory.TOTAL_STAGE_18_RANK)
    STAGE_19 = Stage(0x12, Memory.TOTAL_STAGE_19_RANK)
    

def is_ingame():
    return group(
        Memory.MENU_FLOW_CONTROLLER > 0x05,
        Memory.MENU_STATE == 0x00
    )

def end_screen():
    return group(
        delta(Memory.MENU_STATE) == 0x00,
        Memory.MENU_STATE == 0x002fe350
    )