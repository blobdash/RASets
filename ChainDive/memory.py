from pycheevos.core.helpers import *
from dataclasses import dataclass

@dataclass(frozen=True)
class Memory:
    GRABBED_NODE_Z = float32(0x29a710)
    """
    [Float] Grabbed Node Z
    """

    GRABBED_NODE_Y = float32(0x29a714)
    """
    [Float] Grabbed Node Y
    """

    GRABBED_NODE_X = float32(0x29a718)
    """
    [Float] Grabbed Node X
    """

    STAGE_01_TA_RECORD = dword(0x29a868)
    """
    [32-bit] Stage 01 TA Record (in frames)
    """

    STAGE_02_TA_RECORD = dword(0x29a86c)
    """
    [32-bit] Stage 02 TA Record (in frames)
    """

    STAGE_03_TA_RECORD = dword(0x29a870)
    """
    [32-bit] Stage 03 TA Record (in frames)
    """

    STAGE_04_TA_RECORD = dword(0x29a874)
    """
    [32-bit] Stage 04 TA Record (in frames)
    """

    STAGE_05_TA_RECORD = dword(0x29a878)
    """
    [32-bit] Stage 05 TA Record (in frames)
    """

    STAGE_01_COMBO_ATTACK_RECORD = dword(0x29a87c)
    """
    [32-bit] Stage 01 Combo Attack Record
    // defaults at 0x0a
    """

    STAGE_02_COMBO_ATTACK_RECORD = dword(0x29a880)
    """
    [32-bit] Stage 02 Combo Attack Record
    // defaults at 0x0a
    """

    STAGE_03_COMBO_ATTACK_RECORD = dword(0x29a884)
    """
    [32-bit] Stage 03 Combo Attack Record
    // defaults at 0x0a
    """

    TIME_ATTACK_UNLOCKED = dword(0x29a888)
    """
    [32-bit] Time Attack Unlocked
    // Unlocks on first game clear
    0x00 = Locked
    0x01 = Unlocked
    """

    COMBO_ATTACK_UNLOCKED = dword(0x29a88c)
    """
    [32-bit] Combo Attack Unlocked
    // Unlocks on second game clear
    0x00 = Locked
    0x01 = Unlocked
    """

    NUMBER_OF_GAME_CLEARS = dword(0x29a890)
    """
    [32-bit] Number of game clears
    // Amount of time the game has been completed. Mainly used to unlock TA/CA extra gamemodes
    """

    RESCUE_HP_HUMAN_1 = dword(0x29b640)
    """
    [32-bit] Rescue HP Human 1
    // used to calculate rescue rank
    // Stage 10 : Teal's HP
    // Stage 13 : Princess Aphrodia HP
    // Stage 16 : Arakina HP
    0x64 = Max
    0x00 = Dead
    """

    RESCUE_HP_HUMAN_2 = dword(0x29b644)
    """
    [32-bit] Rescue HP Human 2
    // used to calculate rescue rank
    // Stage 16 : Iora HP
    0x64 = Max
    0x00 = Dead
    """

    RESCUE_HP_1 = dword(0x2a6330)
    """
    [32-bit] Rescue HP 1
    // used to calculate rescue rank
    // Stage 6 : Heli 1 HP
    0x2bc = Max
    0x000 = Dead
    // Stage 8 : Plane HP
    """

    RESCUE_HP_2 = dword(0x2a6334)
    """
    [32-bit] Rescue HP 2
    // used to calculate rescue rank
    // Stage 6 : Heli 2 HP
    0x2bc = Max
    0x000 = Dead
    """

    RESCUE_HP_3 = dword(0x2a6338)
    """
    [32-bit] Rescue HP 3
    // used to calculate rescue rank
    // Stage 6 : Heli 3 HP
    0x2bc = Max
    0x000 = Dead
    """

    RESCUE_HP_4 = dword(0x2a633c)
    """
    [32-bit] Rescue HP 4
    // used to calculate rescue rank
    // Stage 6 : Heli 4 HP
    0x2bc = Max
    0x000 = Dead
    """

    CURRENT_ANIMATION = dword(0x2a7a80)
    """
    [32-bit] Current Animation
    """

    ANIMATION_FRAME_CYCLE_COUNTER = dword(0x2a7a88)
    """
    [32-bit] Animation Frame Cycle Counter
    """

    PLAYER_Z = float32(0x2f4f24)
    """
    [Float] Player Z
    """

    PLAYER_Y = float32(0x2f4f28)
    """
    [Float] Player Y
    """

    PLAYER_X = float32(0x2f4f2c)
    """
    [Float] Player X
    """

    TIME_ATTACK_TIMER_ON_END_SCREEN_STAGE_01 = dword(0x2fe110)
    """
    [32-bit] Time Attack Timer on End Screen Stage 01
    """

    TIME_ATTACK_TIMER_ON_END_SCREEN_STAGE_02 = dword(0x2fe120)
    """
    [32-bit] Time Attack Timer on End Screen Stage 02
    """

    TIME_ATTACK_TIMER_ON_END_SCREEN_STAGE_03 = dword(0x2fe130)
    """
    [32-bit] Time Attack Timer on End Screen Stage 03
    """

    TIME_ATTACK_TIMER_ON_END_SCREEN_STAGE_04 = dword(0x2fe140)
    """
    [32-bit] Time Attack Timer on End Screen Stage 04
    """

    TIME_ATTACK_TIMER_ON_END_SCREEN_STAGE_05 = dword(0x2fe150)
    """
    [32-bit] Time Attack Timer on End Screen Stage 05
    """

    COMBO_ATTACK_COMBO_ON_END_SCREEN_STAGE_01 = dword(0x2fe160)
    """
    [32-bit] Combo Attack Combo on End Screen Stage 01
    """

    COMBO_ATTACK_COMBO_ON_END_SCREEN_STAGE_02 = dword(0x2fe170)
    """
    [32-bit] Combo Attack Combo on End Screen Stage 02
    """

    COMBO_ATTACK_COMBO_ON_END_SCREEN_STAGE_03 = dword(0x2fe180)
    """
    [32-bit] Combo Attack Combo on End Screen Stage 03
    """

    ENEMY_RANK_ON_END_SCREEN = byte(0x2fe800)
    """
    [8-bit] Enemy Rank on End Screen
    0x00 = S
    0x01 = A
    0x02 = B
    0x03 = C
    0x04 = D
    0x05 = E
    // Going further results in reading in VRAM
    """

    DAMAGE_RANK_ON_END_SCREEN = byte(0x2fe801)
    """
    [8-bit] Damage Rank on End Screen
    0x00 = S
    0x01 = A
    0x02 = B
    0x03 = C
    0x04 = D
    0x05 = E
    // Going further results in reading in VRAM
    """

    TIME_RANK_ON_END_SCREEN = byte(0x2fe803)
    """
    [8-bit] Time Rank on End Screen
    0x00 = S
    0x01 = A
    0x02 = B
    0x03 = C
    0x04 = D
    0x05 = E
    // Going further results in reading in VRAM
    """

    RESCUE_RANK_ON_END_SCREEN = byte(0x2fe805)
    """
    [8-bit] Rescue Rank on End Screen
    0x00 = S
    0x01 = A
    0x02 = B
    0x03 = C
    0x04 = D
    0x05 = E
    // Going further results in reading in VRAM
    """

    COMBO_RANK_ON_END_SCREEN = byte(0x2fe806)
    """
    [8-bit] Combo Rank on End Screen
    0x00 = S
    0x01 = A
    0x02 = B
    0x03 = C
    0x04 = D
    0x05 = E
    // Going further results in reading in VRAM
    """

    TOTAL_RANK_ON_END_SCREEN = byte(0x2fe807)
    """
    [8-bit] Total Rank on End Screen
    0x00 = S
    0x01 = A
    0x02 = B
    0x03 = C
    0x04 = D
    0x05 = E
    // Going further results in reading in VRAM
    """

    FMV_PLAYING = dword(0x3542f4)
    """
    [32-bit] FMV Playing
    0x00 = No
    0x01 = Yes
    """

    CURRENT_COMBO = dword(0x36c3c8)
    """
    [32-bit] Current Combo
    """

    PAUSED = dword(0x36c448)
    """
    [32-bit] Paused
    0x00 = No
    0x01 = Paused
    """

    CURRENT_STAGE_ID = dword(0x36c614)
    """
    [32-bit] Current Stage ID
    0x00 = Stage 01 Turba Occupied Zone
    0x01 = Stage 02 Nayarseri City
    0x02 = Stage 03 Legacy of the Exceeders
    0x03 = Stage 04 Giant Observatory
    0x04 = Stage 05 Jedda's Laboratory
    0x05 = Stage 06 Underground Science City
    0x06 = Stage 07 Ragnarok Ruins
    0x07 = Stage 08 Elm Air Transport Flight
    0x08 = Stage 09 Ruins of Sur
    0x09 = Stage 10 Collapsing Ruins of Sur
    0x0a = Stage 11 Antimatter Storage
    0x0b = Stage 12 Omega Base
    0x0c = Stage 13 Snowbound Agora Valley
    0x0d = Stage 14 Agora Valley Rift
    0x0e = Stage 15 Mount Atna Comm Tower
    0x0f = Stage 16 Skies over Atna City
    0x10 = Stage 17 Erupting Elzrem
    0x11 = Stage 18 Inside Elzrem
    0x12 = Stage 19 Egg of the Gods
    0x13 = Training 1/2/3
    0x14 = Turba Occupied Zone Time Attack
    0x15 = Ruins of Sur Time Attack
    0x16 = Collapsing Ruins of Sur Time Attack
    0x17 = Antimatter Storage Time Attack
    0x18 = Erupting Elzrem Time Attack
    0x19 = Turba Occupied Zone Combo Attack
    0x1a = Mount Atna Comm Tower Combo Attack
    0x1b = Egg of the Gods Combo Attack
    """

    ENEMY_RANK_VALUE = dword(0x36c630)
    """
    [32-bit] Enemy Rank Value
    // Not every kill gives +1, some enemies give more than others
    """

    MAX_COMBO_REACHED_EFFECTIVE_VALUE = dword(0x36c634)
    """
    [32-bit] Max Combo Reached - Effective Value
    // Used to calculate ranking if a combo was ongoing when level is finished. Set to 1 after end screen appears. Useful to cheat and detect rank thresholds. Do not use for logic.
    """

    MAX_COMBO_REACHED = dword(0x36c640)
    """
    [32-bit] Max Combo Reached
    """

    PLAYER_HEALTH = dword(0x36c6a8)
    """
    [32-bit] Player Health
    """

    DAMAGE_TAKEN_IN_LEVEL = dword(0x36c6b0)
    """
    [32-bit] Damage Taken in level
    """

    GROUNDED = dword(0x36c6cc)
    """
    [32-bit] Grounded (logic)
    // Freezing mid air prevents regaining double jump
    0x00 = In the air
    0x01 = Grounded
    """

    GROUNDED_1 = dword(0x36c6d0)
    """
    [32-bit] Grounded (animation control)
    0x00 = In the air
    0x01 = Grounded
    """

    DOUBLE_JUMP_REGISTER = dword(0x36c6dc)
    """
    [32-bit] Double Jump Register
    0x00 = Double Jump Used
    0x01 = Double Jump Available
    """

    TIME_FREEZE_REGISTER = byte(0x36c6f5)
    """
    [8-bit] Time Freeze Register
    0x00 = Not inside Time Freeze
    0x01 = Inside Time Freeze
    // Flipping during a time freeze will stop the time freeze
    // Freezing will cause Shark to get stuck at the end of the time freeze dashes
    // Flipping outside of a time freeze gets Shark stuck (no controls)
    """

    INVINCIBILITY_FRAMES = dword(0x36c788)
    """
    [32-bit] Invincibility Frames
    """

    PICKUP_STATE = byte(0x36c7b0)
    """
    [8-bit] Pickup State
    0x00 = Nothing (manual drop)
    0x01 = Nothing (dropped by hit)
    0x02 = Holding Something
    // while holding, prevents swinging chain, can't regrab
    // flipping while not grabbing prevents grabs/swinging
    """

    GAME_TIMER = dword(0x36c830)
    """
    [32-bit] Game Timer
    """

    MENU_FLOW_CONTROLLER = dword(0x36d454)
    """
    [32-bit] Menu Flow Controller
    0x01 = Sony Logo
    0x02 = Alvion FMV
    0x03 = Title Screen Transition
    0x04 = Title Screen
    0x05 = Main Menu Transition
    0x06 = Main Menu
    0x0e = Start Demo Cutscene (DIGEST03.PSS / DIGEST04.PSS), Ending/Staff Trigger
    """

    TOTAL_STAGE_1_RANK = byte(0x39b520)
    """
    [8-bit] Total Stage 1 Rank (Save Data)
    0x00 = S
    0x01 = A
    0x02 = B
    0x03 = C
    0x04 = D
    0x05 = E
    """

    TOTAL_STAGE_2_RANK = byte(0x39b521)
    """
    [8-bit] Total Stage 2 Rank (Save Data)
    0x00 = S
    0x01 = A
    0x02 = B
    0x03 = C
    0x04 = D
    0x05 = E
    """

    TOTAL_STAGE_3_RANK = byte(0x39b522)
    """
    [8-bit] Total Stage 3 Rank (Save Data)
    0x00 = S
    0x01 = A
    0x02 = B
    0x03 = C
    0x04 = D
    0x05 = E
    """

    TOTAL_STAGE_4_RANK = byte(0x39b523)
    """
    [8-bit] Total Stage 4 Rank (Save Data)
    0x00 = S
    0x01 = A
    0x02 = B
    0x03 = C
    0x04 = D
    0x05 = E
    """

    TOTAL_STAGE_5_RANK = byte(0x39b524)
    """
    [8-bit] Total Stage 5 Rank (Save Data)
    0x00 = S
    0x01 = A
    0x02 = B
    0x03 = C
    0x04 = D
    0x05 = E
    """

    TOTAL_STAGE_6_RANK = byte(0x39b525)
    """
    [8-bit] Total Stage 6 Rank (Save Data)
    0x00 = S
    0x01 = A
    0x02 = B
    0x03 = C
    0x04 = D
    0x05 = E
    """

    TOTAL_STAGE_7_RANK = byte(0x39b526)
    """
    [8-bit] Total Stage 7 Rank (Save Data)
    0x00 = S
    0x01 = A
    0x02 = B
    0x03 = C
    0x04 = D
    0x05 = E
    """

    TOTAL_STAGE_8_RANK = byte(0x39b527)
    """
    [8-bit] Total Stage 8 Rank (Save Data)
    0x00 = S
    0x01 = A
    0x02 = B
    0x03 = C
    0x04 = D
    0x05 = E
    """

    TOTAL_STAGE_9_RANK = byte(0x39b528)
    """
    [8-bit] Total Stage 9 Rank (Save Data)
    0x00 = S
    0x01 = A
    0x02 = B
    0x03 = C
    0x04 = D
    0x05 = E
    """

    TOTAL_STAGE_10_RANK = byte(0x39b529)
    """
    [8-bit] Total Stage 10 Rank (Save Data)
    0x00 = S
    0x01 = A
    0x02 = B
    0x03 = C
    0x04 = D
    0x05 = E
    """

    TOTAL_STAGE_11_RANK = byte(0x39b52a)
    """
    [8-bit] Total Stage 11 Rank (Save Data)
    0x00 = S
    0x01 = A
    0x02 = B
    0x03 = C
    0x04 = D
    0x05 = E
    """

    TOTAL_STAGE_12_RANK = byte(0x39b52b)
    """
    [8-bit] Total Stage 12 Rank (Save Data)
    0x00 = S
    0x01 = A
    0x02 = B
    0x03 = C
    0x04 = D
    0x05 = E
    """

    TOTAL_STAGE_13_RANK = byte(0x39b52c)
    """
    [8-bit] Total Stage 13 Rank (Save Data)
    0x00 = S
    0x01 = A
    0x02 = B
    0x03 = C
    0x04 = D
    0x05 = E
    """

    TOTAL_STAGE_14_RANK = byte(0x39b52d)
    """
    [8-bit] Total Stage 14 Rank (Save Data)
    0x00 = S
    0x01 = A
    0x02 = B
    0x03 = C
    0x04 = D
    0x05 = E
    """

    TOTAL_STAGE_15_RANK = byte(0x39b52e)
    """
    [8-bit] Total Stage 15 Rank (Save Data)
    0x00 = S
    0x01 = A
    0x02 = B
    0x03 = C
    0x04 = D
    0x05 = E
    """

    TOTAL_STAGE_16_RANK = byte(0x39b52f)
    """
    [8-bit] Total Stage 16 Rank (Save Data)
    0x00 = S
    0x01 = A
    0x02 = B
    0x03 = C
    0x04 = D
    0x05 = E
    """

    TOTAL_STAGE_17_RANK = byte(0x39b530)
    """
    [8-bit] Total Stage 17 Rank (Save Data)
    0x00 = S
    0x01 = A
    0x02 = B
    0x03 = C
    0x04 = D
    0x05 = E
    """

    TOTAL_STAGE_18_RANK = byte(0x39b531)
    """
    [8-bit] Total Stage 18 Rank (Save Data)
    0x00 = S
    0x01 = A
    0x02 = B
    0x03 = C
    0x04 = D
    0x05 = E
    """

    TOTAL_STAGE_19_RANK = byte(0x39b532)
    """
    [8-bit] Total Stage 19 Rank (Save Data)
    0x00 = S
    0x01 = A
    0x02 = B
    0x03 = C
    0x04 = D
    0x05 = E
    """

    TOTAL_GAME_RANK = byte(0x39b533)
    """
    [8-bit] Total Game Rank (Save Data)
    0x00 = S
    0x01 = A
    0x02 = B
    0x03 = C
    0x04 = D
    0x05 = E
    """

    MENU_STATE = dword(0x39c118)
    """
    [32-bit] Menu State
    // technically a pointer, points to a 32 byte struct containing current menu info (cursor position, last input, up/down register, animation state)
    // completely static; always points to static addresses
    // when in FMV, lingers to previous menu, check $003adec8 for last loaded FMV, $003542f4 for FMV state
    0x00000000 = Ingame
    0x002fe270 = Main Menu
    0x002fe280 = Options Menu
    0x002fe2c0 = Extra Menu
    0x002fe2d0 = Training Menu
    0x002fe2b0 = Save Menu (same on result screen & main menu)
    0x002fe300 = Time Attack
    0x002fe310 = Combo Attack
    0x002fe330 = Time Attack Result Screen
    0x002fe340 = Combo Attack Result Screen
    0x002fe350 = End Screen
    0x002fe370 = Credits End Screen
    """

    LAST_LOADED_PACK = (0x3adec8)
    """
    [ASCII 14 bytes] Last loaded PACK
    OPENING.PSS = Opening FMV
    ALVNCHMV.PSS = Boot Credits
    DIGEST4.PSS = Title Screen Opening (Demo 1)
    DIGEST3.PSS = Title Screen Opening (Demo 2)
    TUA01.PSS = Tutorial 01
    TUA02.PSS = Tutorial 02
    ENDING.PSS = Ending FMV
    STAFF.PSS = Staff Credits
    HFOLDER1.FLD = On Boot, has initial logo texture

    """

    START_OF_DYNAMIC_MEMORY = (0x3b0e88)
    """
    __________________________
    Start of dynamic memory
    __________________________
    """

