from dataclasses import dataclass

from Options import Choice, OptionGroup, PerGameCommonOptions, Range, Toggle, DefaultOnToggle

class DeathLink(Toggle):
    """
    If enabled, when a player dies, all other players will also die. This is especially punishing
    in SWBTS, as deaths can cause you to lose up to a half hour of progress.
    Use with caution (or with masochistic friends)!
    """
    display_name = "DeathLink"
    default = False

class SpeciesSanity(DefaultOnToggle):
    """
    Shuffles locations into the pool for trading each baby species for the first time.
    Adds 9 locations to the pool.
    """
    display_name = "SpeciesSanity"

class PlanetSanity(DefaultOnToggle):
    """
    Shuffles locations into the pool for visiting each planet for the first time.
    Adds 7 locations to the pool.
    """
    display_name = "PlanetSanity"

class ConsultantSanity(DefaultOnToggle):
    """
    Shuffles locations into the pool for hiring each consultant for the first time.
    Adds 12 locations to the pool.
    """
    display_name = "ConsultantSanity"

class EventSanity(Toggle):
    """
    Shuffles locations into the pool for viewing each life event for the first time.
    DISCLAIMER: This is a terrible, awful setting that I created only for the bit. 
    This adds over 1,200 locations to the pool, and all of them are RNG-based. 
    This will make your game a nightmare. 
    Do this only if you hate yourself. Or your friends.
    (Right now, this also has no logic, so don't say I didn't warn you)
    """
    display_name = "EventSanity"
    default = False

class BureaucracyPercentage(Range):
    """
    Sets the proportion of filler items that fuel the bureaucracy. They serve no purpose,
    but your paperwork will be immaculate. To learn more, file form 322-A with the Bureau
    of the Office of Optimization for Terrestrial Yields.
    If set to zero, bureaucracy fillers will not appear in the pool.
    """
    display_name = "Bureaucracy Filler Percentage"
    range_start = 0
    range_end = 100
    default = 30

class TrapPercentage(Range):
    """
    Sets the proportion of filler items that will be replaced with random traps. The trap effects are as follows:
    Static Trap: Temporarily obscures the screen with static
    Gravity Trap: Temporarily flips the trading screen upside down
    [WIP] Bear Trap: The market loses 40% of its value (Currently non-functional)
    Panic Sale Trap: Forces you to sell a stock instantly
    Short Trap: Instantly begins a short position
    If set to zero, trap fillers will not appear in the pool.
    """
    display_name = "Trap Filler Percentage"
    range_start = 0
    range_end = 100
    default = 20

class HelperPercentage(Range):
    """
    Sets the proportion of filler items that will be replaced with random helpers. The helpful effects are as follows:
    Credit Helper: Increases your starting wealth by 10% of its base value
    [WIP] Bull Helper: The market gains 40% of its value (Currently non-functional)
    If set to zero, helper fillers will not appear in the pool.
    The remaining percentage of filler items will be distributed among random consumable credit boosts.
    """
    display_name = "Helper Filler Percentage"
    range_start = 0
    range_end = 100
    default = 20

class NumberOfGoldTrophiesRequired(Range):
    """
    Victory condition. To complete your game, achieve gold trophy on the specified number of campaigns.
    """
    display_name = "Number of Gold Trophies Required for Victory"
    range_start = 1
    range_end = 14
    default = 5

@dataclass
class SWBTSAPOptions(PerGameCommonOptions):
    deathlink: DeathLink
    speciessanity: SpeciesSanity
    planetsanity: PlanetSanity
    consultantsanity: ConsultantSanity
    eventsanity: EventSanity
    filler_bureaucracy_percentage: BureaucracyPercentage
    filler_trap_percentage: TrapPercentage
    filler_helper_percentage: HelperPercentage
    numberofgoldtrophiesrequired: NumberOfGoldTrophiesRequired

options_presets = {
    "Normal": {
        "deathlink": False,
        "speciessanity": True,
        "planetsanity": True,
        "consultantsanity": True,
        "eventsanity": False,
        "filler_bureaucracy_percentage": 30,
        "filler_trap_percentage": 20,
        "filler_helper_percentage": 20,
        "numberofgoldtrophiesrequired": 14,
    }
}