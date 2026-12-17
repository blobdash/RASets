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
    
    @achievement(661206)
    def combo_attack_unlock(self, ach: Achievement):
        ach.add_core(unlock_ca())
    
    @achievement(661207)
    def stage01_notimefreeze(self, ach: Achievement):
        ach.add_core(no_time_freeze(Stages.STAGE_01))
    
    @achievement(661214)
    def stage02_tt(self, ach: Achievement):
        ach.add_core(time_trial(Stages.STAGE_02, 1, 40))
    
    @achievement(661215)
    def stage04_nohit(self, ach: Achievement):
        ach.add_core(nohit(Stages.STAGE_04))

    @achievement(661216)
    def stage06_nohelidmg(self, ach: Achievement):
        ach.add_core(allhelihp(Stages.STAGE_06))
    
    @achievement(661217)
    def stage07_combochallenge(self, ach: Achievement):
        ach.add_core(combochallenge(Stages.STAGE_07, 50))
    
    @achievement(661218)
    def stage09_tt(self, ach: Achievement):
        ach.add_core(time_trial(Stages.STAGE_09, 2, 0))
    
    @achievement(661219)
    def stage10_nodrop(self, ach: Achievement):
        ach.add_core(nodrop(Stages.STAGE_10))
    
    @achievement(661220)
    def stage11_floorislava(self, ach: Achievement):
        ach.add_core(floorislava(Stages.STAGE_11))
    
    @achievement(661221)
    def stage12_damageRankS(self, ach: Achievement):
        ach.add_core(nohit(Stages.STAGE_12, 20))
    
    @achievement(661222)
    def stage13_noprincessdmg(self, ach: Achievement):
        ach.add_core(princessnodmg(Stages.STAGE_13))

    @achievement(661253)
    def stage15_rescueRankS(self, ach: Achievement):
        ach.add_core(arakinaiora_nodmg(Stages.STAGE_15))

    @achievement(661208)
    def stage16_notimefreeze(self, ach: Achievement):
        ach.add_core(no_time_freeze(Stages.STAGE_16))

    @achievement(661223)
    def stage17_damageRankS(self, ach: Achievement):
        ach.add_core(nohit(Stages.STAGE_17, 10))

    @achievement(661209)
    def stage18_notimefreeze(self, ach: Achievement):
        ach.add_core(no_time_freeze(Stages.STAGE_18))
    
    @achievement(660309)
    def stage_01_ta(self, ach: Achievement):
        ach.add_core(Stages.TA_STAGE_01.cleared(0, 40))
    
    @achievement(660310)
    def stage_02_ta(self, ach: Achievement):
        ach.add_core(Stages.TA_STAGE_02.cleared(1, 30))
    
    @achievement(660311)
    def stage_03_ta(self, ach: Achievement):
        ach.add_core(Stages.TA_STAGE_03.cleared(0, 30))
    
    @achievement(660312)
    def stage_04_ta(self, ach: Achievement):
        ach.add_core(Stages.TA_STAGE_04.cleared(2, 40))

    @achievement(660313)
    def stage_05_ta(self, ach: Achievement):
        ach.add_core(Stages.TA_STAGE_05.cleared(1, 15))
    
    @achievement(660322)
    def stage_01_ca(self, ach: Achievement):
        ach.add_core(Stages.CA_STAGE_01.cleared(50))
    
    @achievement(660323)
    def stage_02_ca(self, ach: Achievement):
        ach.add_core(Stages.CA_STAGE_02.cleared(40))
    
    @achievement(660324)
    def stage_03_ca(self, ach: Achievement):
        ach.add_core(Stages.CA_STAGE_03.cleared(50))
    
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

    @leaderboard(181127)
    def stage_01_lb(self, lb: Leaderboard):
        Stages.STAGE_01.lb_time(lb)
    
    @leaderboard(181128)
    def stage_02_lb(self, lb: Leaderboard):
        Stages.STAGE_02.lb_time(lb)
    
    @leaderboard(181129)
    def stage_03_lb(self, lb: Leaderboard):
        Stages.STAGE_03.lb_time(lb)
    
    @leaderboard(181130)
    def stage_04_lb(self, lb: Leaderboard):
        Stages.STAGE_04.lb_time(lb)
    
    @leaderboard(181131)
    def stage_05_lb(self, lb: Leaderboard):
        Stages.STAGE_05.lb_time(lb)
    
    @leaderboard(181132)
    def stage_06_lb(self, lb: Leaderboard):
        Stages.STAGE_06.lb_time(lb)
    
    @leaderboard(181133)
    def stage_07_lb(self, lb: Leaderboard):
        Stages.STAGE_07.lb_time(lb)
    
    @leaderboard(181134)
    def stage_08_lb(self, lb: Leaderboard):
        Stages.STAGE_08.lb_time(lb)
    
    @leaderboard(181135)
    def stage_09_lb(self, lb: Leaderboard):
        Stages.STAGE_09.lb_time(lb)
    
    @leaderboard(181136)
    def stage_10_lb(self, lb: Leaderboard):
        Stages.STAGE_10.lb_time(lb)
    
    @leaderboard(181137)
    def stage_11_lb(self, lb: Leaderboard):
        Stages.STAGE_11.lb_time(lb)
    
    @leaderboard(181138)
    def stage_12_lb(self, lb: Leaderboard):
        Stages.STAGE_12.lb_time(lb)
    
    @leaderboard(181139)
    def stage_13_lb(self, lb: Leaderboard):
        Stages.STAGE_13.lb_time(lb)
    
    @leaderboard(181140)
    def stage_14_lb(self, lb: Leaderboard):
        Stages.STAGE_14.lb_time(lb)
    
    @leaderboard(181141)
    def stage_15_lb(self, lb: Leaderboard):
        Stages.STAGE_15.lb_time(lb)
    
    @leaderboard(181142)
    def stage_16_lb(self, lb: Leaderboard):
        Stages.STAGE_16.lb_time(lb)
    
    @leaderboard(181143)
    def stage_17_lb(self, lb: Leaderboard):
        Stages.STAGE_17.lb_time(lb)
    
    @leaderboard(181144)
    def stage_18_lb(self, lb: Leaderboard):
        Stages.STAGE_18.lb_time(lb)
    
    @leaderboard(181145)
    def stage_19_lb(self, lb: Leaderboard):
        Stages.STAGE_19.lb_time(lb)
    
    @leaderboard(181146)
    def stage_01_ta_lb(self, lb: Leaderboard):
        Stages.TA_STAGE_01.lb_ta(lb)
    
    @leaderboard(181147)
    def stage_02_ta_lb(self, lb: Leaderboard):
        Stages.TA_STAGE_02.lb_ta(lb)
    
    @leaderboard(181148)
    def stage_03_ta_lb(self, lb: Leaderboard):
        Stages.TA_STAGE_03.lb_ta(lb)
    
    @leaderboard(181149)
    def stage_04_ta_lb(self, lb: Leaderboard):
        Stages.TA_STAGE_04.lb_ta(lb)
    
    @leaderboard(181150)
    def stage_05_ta_lb(self, lb: Leaderboard):
        Stages.TA_STAGE_05.lb_ta(lb)
    
    @leaderboard(181151)
    def stage_01_ca_lb(self, lb: Leaderboard):
        Stages.CA_STAGE_01.lb_ca(lb)
    
    @leaderboard(181152)
    def stage_02_ca_lb(self, lb: Leaderboard):
        Stages.CA_STAGE_02.lb_ca(lb)
    
    @leaderboard(181153)
    def stage_03_ca_lb(self, lb: Leaderboard):
        Stages.CA_STAGE_03.lb_ca(lb)
    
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