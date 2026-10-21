from pycheevos.core.constants import *
from pycheevos.core.helpers import *
from pycheevos.core.value import MemoryValue
from pycheevos.models.leaderboard import Leaderboard

from memory import Memory

class Difficulty:
  EASY = 0x01
  NORMAL = 0x02
  HARD = 0x03

def ptr(value):
  return tbyte(value)

def is_ingame():
  return group(Memory.CURRENT_SCENE_ID == 0x85)

def entered_results():
  return group(
    (delta(Memory.CURRENT_SCENE_ID) == 0x85) &
    (Memory.CURRENT_SCENE_ID == 0x3c)
  )

def distance(dist: int):
  return group(
    entered_results(),
    add_source(Memory.TOTAL_DISTANCE),
    add_source(Memory.TOTAL_DISTANCE_1 * 256),
    value(0x0) < dist,
    add_source(Memory.TOTAL_DISTANCE),
    add_source(Memory.TOTAL_DISTANCE_1 * 256),
    add_source(Memory.CURRENT_RUN_DISTANCE),
    add_source(Memory.CURRENT_RUN_DISTANCE_1 * 256),
    value(0x0) >= dist
  )

def shinies(shiny: int):
  return group(
    entered_results(),
    add_source(Memory.TOTAL_SHINIES),
    add_source(Memory.TOTAL_SHINIES_1 * 256),
    value(0x0) < shiny,
    add_source(Memory.TOTAL_SHINIES),
    add_source(Memory.TOTAL_SHINIES_1 * 256),
    add_source(Memory.CURRENT_RUN_SHINIES),
    add_source(Memory.CURRENT_RUN_SHINIES_1 * 256),
    value(0x0) >= shiny
  )

def shinytarget(shiny: int, difficulty: None | int = None):
  cond = group(
    entered_results(),
    add_source(Memory.CURRENT_RUN_SHINIES),
    add_source(Memory.CURRENT_RUN_SHINIES_1 * 256),
    value(0x0) >= shiny
  )
  if difficulty is not None:
    cond.append(Memory.CURRENT_DIFFICULTY == difficulty)
  return cond

def distancetarget(dist: int, difficulty: None | int = None):
  cond = group(
    entered_results(),
    add_source(Memory.CURRENT_RUN_DISTANCE),
    add_source(Memory.CURRENT_RUN_DISTANCE_1 * 256),
    value(0x0) >= dist
  )
  if difficulty is not None:
    cond.append(Memory.CURRENT_DIFFICULTY == difficulty)
  return cond

def printer_hundo():
  return group(
    Memory.CURRENT_SCENE_ID == 0xe8,
    delta(Memory.TEXTBOX_HEIGHT_TARGET) == 0x90,
    Memory.TEXTBOX_HEIGHT_TARGET == 0x68,
    delta(Memory.TEXTBOX_PRINTING) == 0x01,
    Memory.TEXTBOX_PRINTING == 0x00
  )

def shinyleaderboards(lb: Leaderboard, difficulty: int):
  lb.format = LeaderboardFormat.VALUE
  lb.lower_is_better = False
  lb.add_cancel(always_false())
  lb.add_submit(always_true())
  lb.add_start(group(
    entered_results(),
    Memory.CURRENT_DIFFICULTY == difficulty
  ))
  lb.add_value(group(
    add_source(Memory.CURRENT_RUN_SHINIES),
    add_source(Memory.CURRENT_RUN_SHINIES_1 * 256),
    measured(value(0x0))
  ))

def distanceleaderboards(lb: Leaderboard, difficulty: int):
  lb.format = LeaderboardFormat.VALUE
  lb.add_cancel(always_false())
  lb.add_submit(always_true())
  lb.add_start(group(
    entered_results(),
    Memory.CURRENT_DIFFICULTY == difficulty
  ))
  lb.add_value(group(
    add_source(Memory.CURRENT_RUN_DISTANCE),
    add_source(Memory.CURRENT_RUN_DISTANCE_1 * 256),
    measured(value(0x0))
  ))