from pycheevos.core.constants import *
from pycheevos.core.helpers import *
from pycheevos.core.value import MemoryValue
from pycheevos.models.leaderboard import Leaderboard
from types import NoneType

from memory import Memory

FRAMERATE = 60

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
            end_screen(self),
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
    
    def lb_time(self, lb: Leaderboard):
        lb.lower_is_better = True
        lb.format = LeaderboardFormat.FRAMES
        lb.add_start(group(
            end_screen(self),
            Memory.CURRENT_STAGE_ID == self.STAGEID
        ))
        lb.add_submit(always_true())
        lb.add_cancel(always_false())
        lb.add_value(measured(Memory.GAME_TIMER))

class TAStage:
    STAGEID: int
    SAVEDATA_REC: MemoryValue
    END_SCREEN: MemoryValue

    def __init__(self, STAGEID, SAVEDATA_REC, END_SCREEN) -> None:
        self.STAGEID = STAGEID
        self.SAVEDATA_RANK = SAVEDATA_REC
        self.END_SCREEN = END_SCREEN

    def cleared(self, minutes: int, seconds: int):
        return group(
            ta_end_screen_trigger(self),
            Memory.CURRENT_STAGE_ID == self.STAGEID,
            Memory.GAME_TIMER <= frames(minutes, seconds)
        )
    
    def lb_ta(self, lb: Leaderboard):
        lb.lower_is_better = True
        lb.format = LeaderboardFormat.FRAMES
        lb.add_start(group(
            ta_end_screen(self),
            Memory.CURRENT_STAGE_ID == self.STAGEID
        ))
        lb.add_submit(always_true())
        lb.add_cancel(always_false())
        lb.add_value(measured(Memory.GAME_TIMER))
        
class CAStage:
    STAGEID: int
    SAVEDATA_REC: MemoryValue
    END_SCREEN: MemoryValue

    def __init__(self, STAGEID, SAVEDATA_REC, END_SCREEN) -> None:
        self.STAGEID = STAGEID
        self.SAVEDATA_RANK = SAVEDATA_REC
        self.END_SCREEN = END_SCREEN
    
    def cleared(self, reqcombo: int):
        return group(
            ca_end_screen(self),
            Memory.CURRENT_STAGE_ID == self.STAGEID,
            self.END_SCREEN >= reqcombo
        )
    
    def lb_ca(self, lb: Leaderboard):
        lb.lower_is_better = False
        lb.format = LeaderboardFormat.VALUE
        lb.add_start(group(
            ca_end_screen(self),
            Memory.CURRENT_STAGE_ID == self.STAGEID
        ))
        lb.add_submit(always_true())
        lb.add_cancel(always_false())
        lb.add_value(measured(self.END_SCREEN))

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
    TA_STAGE_01 = TAStage(0x14, Memory.STAGE_01_TA_RECORD, Memory.TIME_ATTACK_TIMER_ON_END_SCREEN_STAGE_01)
    TA_STAGE_02 = TAStage(0x15, Memory.STAGE_02_TA_RECORD, Memory.TIME_ATTACK_TIMER_ON_END_SCREEN_STAGE_02)
    TA_STAGE_03 = TAStage(0x16, Memory.STAGE_03_TA_RECORD, Memory.TIME_ATTACK_TIMER_ON_END_SCREEN_STAGE_03)
    TA_STAGE_04 = TAStage(0x17, Memory.STAGE_04_TA_RECORD, Memory.TIME_ATTACK_TIMER_ON_END_SCREEN_STAGE_04)
    TA_STAGE_05 = TAStage(0x18, Memory.STAGE_05_TA_RECORD, Memory.TIME_ATTACK_TIMER_ON_END_SCREEN_STAGE_05)
    CA_STAGE_01 = CAStage(0x19, Memory.STAGE_01_TA_RECORD, Memory.COMBO_ATTACK_COMBO_ON_END_SCREEN_STAGE_01)
    CA_STAGE_02 = CAStage(0x1a, Memory.STAGE_02_TA_RECORD, Memory.COMBO_ATTACK_COMBO_ON_END_SCREEN_STAGE_02)
    CA_STAGE_03 = CAStage(0x1b, Memory.STAGE_03_TA_RECORD, Memory.COMBO_ATTACK_COMBO_ON_END_SCREEN_STAGE_03)
    

def is_ingame():
    return group(
        (Memory.MENU_FLOW_CONTROLLER == 0x0c) |
        (Memory.MENU_STATE == 0x00)
    )

def level_checkpoint(stage: Stage):
    return group(
        reset_next_if(Memory.MENU_STATE == 0x002fe270),
        and_next(Memory.CURRENT_STAGE_ID == stage.STAGEID),
        and_next(Memory.GAME_TIMER == 0x01),
        (Memory.MENU_FLOW_CONTROLLER == 0x0c).with_hits(1),
    )

def end_screen(stage: Stage):
    if stage.STAGEID == 0x12:
        return group(
            delta(Memory.MENU_STATE) == 0x00,
            Memory.MENU_STATE == 0x002fe370
        )
    else:
        return group(
            delta(Memory.MENU_STATE) == 0x00,
            Memory.MENU_STATE == 0x002fe350
        )

def end_screen_trigger():
    return group(
        trigger(delta(Memory.MENU_STATE) == 0x00),
        trigger(Memory.MENU_STATE == 0x002fe350)
    )

def ta_end_screen(stage: TAStage):
    return group(
        reset_next_if(Memory.MENU_FLOW_CONTROLLER == 0x06),
        and_next(delta(Memory.MENU_FLOW_CONTROLLER) == 0x0b),
        (Memory.MENU_FLOW_CONTROLLER == 0x0c).with_hits(1),
        delta(stage.END_SCREEN) != stage.END_SCREEN
    )

def ta_end_screen_trigger(stage):
    return group(
        reset_next_if(Memory.MENU_FLOW_CONTROLLER == 0x06),
        and_next(delta(Memory.MENU_FLOW_CONTROLLER) == 0x0b),
        (Memory.MENU_FLOW_CONTROLLER == 0x0c).with_hits(1),
        trigger(delta(stage.END_SCREEN) != stage.END_SCREEN)
    )

def ca_end_screen(castage: CAStage):
    return group(
        reset_next_if(Memory.MENU_FLOW_CONTROLLER == 0x06),
        and_next(delta(Memory.MENU_FLOW_CONTROLLER) == 0x0b),
        (Memory.MENU_FLOW_CONTROLLER == 0x0c).with_hits(1),
        delta(castage.END_SCREEN) != castage.END_SCREEN
    )

def unlock_ca():
    return group(
        delta(Memory.COMBO_ATTACK_UNLOCKED) == 0x00,
        Memory.COMBO_ATTACK_UNLOCKED == 0x01,
        delta(Memory.NUMBER_OF_GAME_CLEARS) == 0x01,
        Memory.NUMBER_OF_GAME_CLEARS == 0x02,
        Memory.MENU_STATE == 0x00,
        Memory.MENU_FLOW_CONTROLLER == 0x0e
    )

def no_time_freeze(stage: Stage):
    return group(
        level_checkpoint(stage),
        end_screen_trigger(),
        reset_if(Memory.TIME_FREEZE_REGISTER == 0x01)
    )

def time_trial(stage: Stage, min: int, seconds: int):
    return group(
        level_checkpoint(stage),
        end_screen_trigger(),
        reset_if(Memory.GAME_TIMER > frames(min, seconds))
    )

def nohit(stage: Stage, permitted_dmg: int = 0):
    return group(
        level_checkpoint(stage),
        end_screen_trigger(),
        reset_if(Memory.DAMAGE_TAKEN_IN_LEVEL > permitted_dmg)
    )

def allhelihp(stage: Stage):
    return group(
        level_checkpoint(stage),
        end_screen_trigger(),
        Memory.RESCUE_HP_1 == 700,
        Memory.RESCUE_HP_2 == 700,
        Memory.RESCUE_HP_3 == 700,
        Memory.RESCUE_HP_4 == 700
    )

def nodrop(stage: Stage):
    return group(
        level_checkpoint(stage),
        end_screen_trigger(),
        reset_if(Memory.PICKUP_STATE != 0x02)
    )

def princessnodmg(stage: Stage):
    return group(
        level_checkpoint(stage),
        end_screen_trigger(),
        Memory.RESCUE_HP_HUMAN_1 == 100
    )

def arakinaiora_nodmg(stage: Stage):
    return group(
        level_checkpoint(stage),
        end_screen_trigger(),
        Memory.RESCUE_HP_HUMAN_1 == 100,
        Memory.RESCUE_HP_HUMAN_2 == 100
    )

def combochallenge(stage: Stage, combo: int):
    return group(
        Memory.CURRENT_STAGE_ID == stage.STAGEID,
        Memory.GAME_TIMER > 0x00,
        Memory.MENU_FLOW_CONTROLLER == 0x0c,
        delta(Memory.CURRENT_COMBO) == combo - 1,
        Memory.CURRENT_COMBO == combo
    )

def floorislava(stage: Stage):
    return group(
        level_checkpoint(stage),
        end_screen_trigger(),
        and_next(delta(Memory.GROUNDED) == 0x01),
        reset_if(Memory.GROUNDED == 0x00).with_hits(2)
    )

def frames(min: int, seconds: int):
  return ((min * 60) + seconds) * FRAMERATE