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

@achievement_set(
    assets=assets,
    author="blobdash"
)
class BlobDashSet(AchievementSet):
    def __init__(self):
        super().__init__(
            game_id=37962,
            title="~Homebrew~ Blob Dash"
        )
    
    @achievement(645921)
    def dist_25(self, ach: Achievement):
        ach.add_core(distancetarget(25))
    
    @achievement(645922)
    def dist_50(self, ach: Achievement):
        ach.add_core(distancetarget(50))
    
    @achievement(645923)
    def dist_75(self, ach: Achievement):
        ach.add_core(distancetarget(75))
    
    @achievement(645924)
    def dist_100(self, ach: Achievement):
        ach.add_core(distancetarget(100))
    
    @achievement(645925)
    def dist_1000(self, ach: Achievement):
        ach.add_core(distance(1000))
    
    @achievement(645926)
    def dist_2500(self, ach: Achievement):
        ach.add_core(distance(2500))
    
    @achievement(645915)
    def shiny_25(self, ach: Achievement):
        ach.add_core(shinies(25))
    
    @achievement(645916)
    def shiny_50(self, ach: Achievement):
        ach.add_core(shinies(50))
    
    @achievement(645917)
    def shiny_100(self, ach: Achievement):
        ach.add_core(shinies(100))
    
    @achievement(645918)
    def shiny_250(self, ach: Achievement):
        ach.add_core(shinies(250))
    
    @achievement(645919)
    def shiny_500(self, ach: Achievement):
        ach.add_core(shinies(500))
    
    @achievement(645920)
    def shiny_1000(self, ach: Achievement):
        ach.add_core(shinies(1000))

    @achievement(645927)
    def shiny_150_single(self, ach: Achievement):
        ach.add_core(shinytarget(150))
    
    @achievement(645928)
    def shiny_50_single_hard(self, ach: Achievement):
        ach.add_core(shinytarget(50, Difficulty.HARD))
    
    @achievement(645929)
    def dist_250_single(self, ach: Achievement):
        ach.add_core(distancetarget(250))
    
    @achievement(645930)
    def dist_75_single_hard(self, ach: Achievement):
        ach.add_core(distancetarget(75, Difficulty.HARD))
    
    @achievement(645931)
    def print_hundo(self, ach: Achievement):
        ach.add_core(printer_hundo())
    
    @leaderboard(175625)
    def shiny_easy(self, lb: Leaderboard):
        shinyleaderboards(lb, Difficulty.EASY)
    
    @leaderboard(175626)
    def shiny_normal(self, lb: Leaderboard):
        shinyleaderboards(lb, Difficulty.NORMAL)
    
    @leaderboard(175627)
    def shiny_hard(self, lb: Leaderboard):
        shinyleaderboards(lb, Difficulty.HARD)
    
    @leaderboard(175628)
    def distance_easy(self, lb: Leaderboard):
        distanceleaderboards(lb, Difficulty.EASY)
    
    @leaderboard(175629)
    def distance_normal(self, lb: Leaderboard):
        distanceleaderboards(lb, Difficulty.NORMAL)
    
    @leaderboard(175630)
    def distance_hard(self, lb: Leaderboard):
        distanceleaderboards(lb, Difficulty.HARD)

if __name__=="__main__":
    BlobDashSet().save("output/")
