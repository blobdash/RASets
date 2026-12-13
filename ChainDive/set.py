from itertools import islice
import os
from turtle import speed
from pycheevos.models.leaderboard import Leaderboard
from pycheevos.models.set import AchievementSet
from pycheevos.models.achievement import Achievement
from pycheevos.core.helpers import *
from pycheevos.core.constants import *

from logic import *
from memory import Memory
from framework import achievement, achievement_set, leaderboard

import assets
import subassets

@achievement_set(
    assets=assets,
    author="blobdash"
)
class ChainDiveSet(AchievementSet):
    def __init__(self):
        super().__init__(
            game_id=27503,
            title="ChainDive"
        )
    
    @achievement(660231)
    def stage_01_clear(self, ach: Achievement):
        ach.add_core(Stages.STAGE_01.cleared())
    
    @achievement(660232)
    def stage_02_clear(self, ach: Achievement):
        ach.add_core(Stages.STAGE_02.cleared())
    
    @achievement(660233)
    def stage_03_clear(self, ach: Achievement):
        ach.add_core(Stages.STAGE_03.cleared())
    
    @achievement(660234)
    def stage_04_clear(self, ach: Achievement):
        ach.add_core(Stages.STAGE_04.cleared())
    
    @achievement(660235)
    def stage_05_clear(self, ach: Achievement):
        ach.add_core(Stages.STAGE_05.cleared())
    
    @achievement(660236)
    def stage_06_clear(self, ach: Achievement):
        ach.add_core(Stages.STAGE_06.cleared())
    
    @achievement(660237)
    def stage_07_clear(self, ach: Achievement):
        ach.add_core(Stages.STAGE_07.cleared())
    
    @achievement(660238)
    def stage_08_clear(self, ach: Achievement):
        ach.add_core(Stages.STAGE_08.cleared())
    
    @achievement(660239)
    def stage_09_clear(self, ach: Achievement):
        ach.add_core(Stages.STAGE_09.cleared())

    @achievement(660240)
    def stage_10_clear(self, ach: Achievement):
        ach.add_core(Stages.STAGE_10.cleared())
    
    @achievement(660241)
    def stage_11_clear(self, ach: Achievement):
        ach.add_core(Stages.STAGE_11.cleared())
    
    @achievement(660242)
    def stage_12_clear(self, ach: Achievement):
        ach.add_core(Stages.STAGE_12.cleared())
    
    @achievement(660243)
    def stage_13_clear(self, ach: Achievement):
        ach.add_core(Stages.STAGE_13.cleared())
    
    @achievement(660244)
    def stage_14_clear(self, ach: Achievement):
        ach.add_core(Stages.STAGE_14.cleared())
    
    @achievement(660245)
    def stage_15_clear(self, ach: Achievement):
        ach.add_core(Stages.STAGE_15.cleared())
    
    @achievement(660246)
    def stage_16_clear(self, ach: Achievement):
        ach.add_core(Stages.STAGE_16.cleared())
    
    @achievement(660247)
    def stage_17_clear(self, ach: Achievement):
        ach.add_core(Stages.STAGE_17.cleared())
    
    @achievement(660248)
    def stage_18_clear(self, ach: Achievement):
        ach.add_core(Stages.STAGE_18.cleared())
    
    @achievement(660249)
    def stage_19_clear(self, ach: Achievement):
        ach.add_core(Stages.STAGE_19.cleared())
    
    @achievement(660250)
    def stage_01_A(self, ach: Achievement):
        ach.add_core(Stages.STAGE_01.cleared(Rank.A))
    
    @achievement(660251)
    def stage_02_A(self, ach: Achievement):
        ach.add_core(Stages.STAGE_02.cleared(Rank.A))
    
    @achievement(660252)
    def stage_03_A(self, ach: Achievement):
        ach.add_core(Stages.STAGE_03.cleared(Rank.A))
    
    @achievement(660253)
    def stage_04_A(self, ach: Achievement):
        ach.add_core(Stages.STAGE_04.cleared(Rank.A))
    
    @achievement(660254)
    def stage_05_A(self, ach: Achievement):
        ach.add_core(Stages.STAGE_05.cleared(Rank.A))
    
    @achievement(660255)
    def stage_06_A(self, ach: Achievement):
        ach.add_core(Stages.STAGE_06.cleared(Rank.A))
    
    @achievement(660256)
    def stage_07_A(self, ach: Achievement):
        ach.add_core(Stages.STAGE_07.cleared(Rank.A))
    
    @achievement(660257)
    def stage_08_A(self, ach: Achievement):
        ach.add_core(Stages.STAGE_08.cleared(Rank.A))
    
    @achievement(660258)
    def stage_09_A(self, ach: Achievement):
        ach.add_core(Stages.STAGE_09.cleared(Rank.A))
    
    @achievement(660259)
    def stage_10_A(self, ach: Achievement):
        ach.add_core(Stages.STAGE_10.cleared(Rank.A))
    
    @achievement(660260)
    def stage_11_A(self, ach: Achievement):
        ach.add_core(Stages.STAGE_11.cleared(Rank.A))
    
    @achievement(660261)
    def stage_12_A(self, ach: Achievement):
        ach.add_core(Stages.STAGE_12.cleared(Rank.A))
    
    @achievement(660262)
    def stage_13_A(self, ach: Achievement):
        ach.add_core(Stages.STAGE_13.cleared(Rank.A))
    
    @achievement(660263)
    def stage_14_A(self, ach: Achievement):
        ach.add_core(Stages.STAGE_14.cleared(Rank.A))
    
    @achievement(660264)
    def stage_15_A(self, ach: Achievement):
        ach.add_core(Stages.STAGE_15.cleared(Rank.A))
    
    @achievement(660265)
    def stage_16_A(self, ach: Achievement):
        ach.add_core(Stages.STAGE_16.cleared(Rank.A))
    
    @achievement(660266)
    def stage_17_A(self, ach: Achievement):
        ach.add_core(Stages.STAGE_17.cleared(Rank.A))
    
    @achievement(660267)
    def stage_18_A(self, ach: Achievement):
        ach.add_core(Stages.STAGE_18.cleared(Rank.A))
    
    @achievement(660268)
    def stage_19_A(self, ach: Achievement):
        ach.add_core(Stages.STAGE_19.cleared(Rank.A))

# Subset - S Ranks

@achievement_set(
    assets=subassets,
    author="blobdash",
    subset_id=50034,
    base_id=10000
)
class ChainDiveSubSet(AchievementSet):
    def __init__(self):
        super().__init__(
            game_id=27503,
            title="ChainDive"
        )

    @achievement(659818)
    def stage_01_S(self, ach: Achievement):
        ach.add_core(Stages.STAGE_01.cleared(Rank.S))
    
    @achievement(659819)
    def stage_02_S(self, ach: Achievement):
        ach.add_core(Stages.STAGE_02.cleared(Rank.S))
    
    @achievement(659820)
    def stage_03_S(self, ach: Achievement):
        ach.add_core(Stages.STAGE_03.cleared(Rank.S))
    
    @achievement(659821)
    def stage_04_S(self, ach: Achievement):
        ach.add_core(Stages.STAGE_04.cleared(Rank.S))
    
    @achievement(659822)
    def stage_05_S(self, ach: Achievement):
        ach.add_core(Stages.STAGE_05.cleared(Rank.S))
    
    @achievement(659823)
    def stage_06_S(self, ach: Achievement):
        ach.add_core(Stages.STAGE_06.cleared(Rank.S))
    
    @achievement(659824)
    def stage_07_S(self, ach: Achievement):
        ach.add_core(Stages.STAGE_07.cleared(Rank.S))
    
    @achievement(659825)
    def stage_08_S(self, ach: Achievement):
        ach.add_core(Stages.STAGE_08.cleared(Rank.S))
    
    @achievement(659826)
    def stage_09_S(self, ach: Achievement):
        ach.add_core(Stages.STAGE_09.cleared(Rank.S))
    
    @achievement(659827)
    def stage_10_S(self, ach: Achievement):
        ach.add_core(Stages.STAGE_10.cleared(Rank.S))
    
    @achievement(659828)
    def stage_11_S(self, ach: Achievement):
        ach.add_core(Stages.STAGE_11.cleared(Rank.S))
    
    @achievement(659829)
    def stage_12_S(self, ach: Achievement):
        ach.add_core(Stages.STAGE_12.cleared(Rank.S))
    
    @achievement(659830)
    def stage_13_S(self, ach: Achievement):
        ach.add_core(Stages.STAGE_13.cleared(Rank.S))
    
    @achievement(659831)
    def stage_14_S(self, ach: Achievement):
        ach.add_core(Stages.STAGE_14.cleared(Rank.S))
    
    @achievement(659832)
    def stage_15_S(self, ach: Achievement):
        ach.add_core(Stages.STAGE_15.cleared(Rank.S))
    
    @achievement(659833)
    def stage_16_S(self, ach: Achievement):
        ach.add_core(Stages.STAGE_16.cleared(Rank.S))
    
    @achievement(659834)
    def stage_17_S(self, ach: Achievement):
        ach.add_core(Stages.STAGE_17.cleared(Rank.S))
    
    @achievement(659835)
    def stage_18_S(self, ach: Achievement):
        ach.add_core(Stages.STAGE_18.cleared(Rank.S))
    
    @achievement(659836)
    def stage_19_S(self, ach: Achievement):
        ach.add_core(Stages.STAGE_19.cleared(Rank.S))

if __name__=="__main__":
    ChainDiveSet().save("output/")
    ChainDiveSubSet().save("output/subset/")

    # append subset output to main output, cleaner one file output (pycheevos save() will overwrite existing -User.txt if present,
    # preventing the subset from being written to the same -User.txt automatically)
    with open(f'output/subset/{ChainDiveSet().game_id}-User.txt', "r") as infile:
        with open(f'output/{ChainDiveSet().game_id}-User.txt', "a") as outfile:
            outfile.writelines(islice(infile, 2, None))
    os.remove(f'output/subset/{ChainDiveSet().game_id}-User.txt')
    os.rmdir('output/subset/')