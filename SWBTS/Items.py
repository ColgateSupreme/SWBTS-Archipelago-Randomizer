from typing import Dict, NamedTuple, Optional, TYPE_CHECKING
from BaseClasses import Item, ItemClassification
import logging
if TYPE_CHECKING:
    from .World import SWBTSAP

class ItemData(NamedTuple):
    code: Optional[int]
    progression: bool
    event: bool = False
    trap: bool = False

base_item_id = 1

item_table_filler: Dict[str, ItemData] = {
    "Coffee Reimbursement (25 Credits)": ItemData(base_item_id, False),
    "Expense Report (75 Credits)": ItemData(base_item_id + 1, False),
    "Spaceship Parking Validation (100 Credits)": ItemData(base_item_id + 2, False),
    "Pocket Change (250 Credits)": ItemData(base_item_id + 3, False),
    "Found Credits (500 Credits)": ItemData(base_item_id + 4, False),
    "Tax Refund (1,000 Credits)": ItemData(base_item_id + 5, False),
    "Corporate Subsidy (2,500 Credits)": ItemData(base_item_id + 6, False),
    "Bank Heist (5,000 Credits)": ItemData(base_item_id + 7, False),
}

item_table_bureaucracy: Dict[str, ItemData] = {
    "Administrative Review": ItemData(base_item_id + 8, False),
    "Mandatory Survey": ItemData(base_item_id + 9, False),
    "Additional Paperwork": ItemData(base_item_id + 10, False),
    "Regulatory Compliance Form": ItemData(base_item_id + 11, False),
    "Market Research Questionnaire": ItemData(base_item_id + 12, False),
    "Quarterly Performance Audit": ItemData(base_item_id + 13, False),
    "Interstellar Tax Documentation": ItemData(base_item_id + 14, False),
}

item_table_campaigns: Dict[str, ItemData] = {
    "Unlock Campaign: Mr. Zip It": ItemData(base_item_id + 15, True),
    "Unlock Campaign: Wenbill": ItemData(base_item_id + 16, True),
    "Unlock Campaign: Holmit Miskie": ItemData(base_item_id + 17, True),
    "Unlock Campaign: Nuria Voll": ItemData(base_item_id + 18, True),
    "Unlock Campaign: Rep. Hoddle": ItemData(base_item_id + 19, True),
    "Unlock Campaign: B'ho Maximum": ItemData(base_item_id + 20, True),
    "Unlock Campaign: Fulds": ItemData(base_item_id + 21, True),
    "Unlock Campaign: Avett Clime": ItemData(base_item_id + 22, True),
    "Unlock Campaign: Citizen Grumble": ItemData(base_item_id + 23, True),
    "Unlock Campaign: Wengrave Shup": ItemData(base_item_id + 24, True),
    "Unlock Campaign: xX_Terror23_Xx": ItemData(base_item_id + 25, True),
    "Unlock Campaign: Wenbill's Nightmare": ItemData(base_item_id + 26, True),
    "Unlock Campaign: Grob Olk": ItemData(base_item_id + 27, True),
}

item_table_planets: Dict[str, ItemData] = {
    "Unlock Planet: Cantor Vantis": ItemData(base_item_id + 28, True),
    "Unlock Planet: Gooble Gibby": ItemData(base_item_id + 29, True),
    "Unlock Planet: Infernus Axion": ItemData(base_item_id + 30, True),
    "Unlock Planet: MONTO CLASSICA MXV": ItemData(base_item_id + 31, True),
    "Unlock Planet: Rimos-7": ItemData(base_item_id + 32, True),
    "Unlock Planet: Sequa Lux": ItemData(base_item_id + 33, True),
}

item_table_consultants: Dict[str, ItemData] = {
    "Unlock Consultant: Representative Bobbo": ItemData(base_item_id + 34, True),
    "Unlock Consultant: Chad Shakespeare": ItemData(base_item_id + 35, True),
    "Unlock Consultant: Arbiter Filigree": ItemData(base_item_id + 36, True),
    "Unlock Consultant: Frickin' Redacted": ItemData(base_item_id + 37, True),
    "Unlock Consultant: Confused Jampus": ItemData(base_item_id + 38, True),
    "Unlock Consultant: Economic Assessor Lorton": ItemData(base_item_id + 39, True),
    "Unlock Consultant: Farmer Popkin": ItemData(base_item_id + 40, True),
    "Unlock Consultant: Soup Starstream": ItemData(base_item_id + 41, True),
    "Unlock Consultant: SWARM BABY LOVE FOREVER": ItemData(base_item_id + 42, True),
    "Unlock Consultant: Weaver": ItemData(base_item_id + 43, True),
    "Unlock Consultant: Woohoo Charlie": ItemData(base_item_id + 44, True),
    "Unlock Consultant: Thought Leader Yugon": ItemData(base_item_id + 45, True),
    "Unlock Consultant: Ex-Cultist Nilla": ItemData(base_item_id + 46, True),
}

item_table_traps: Dict[str, ItemData] = {
    "Static Trap": ItemData(base_item_id + 47, False, False, True),
    "Gravity Trap": ItemData(base_item_id + 48, False, False, True),
    "Bear Trap": ItemData(base_item_id + 49, False, False, True),
    "Panic Sale Trap": ItemData(base_item_id + 50, False, False, True),
    "Short Trap": ItemData(base_item_id + 51, False, False, True),
}

item_table_helpers: Dict[str, ItemData] = {
    "Credit Helper": ItemData(base_item_id + 52, False),
    "Bull Helper": ItemData(base_item_id + 53, False),
}

item_table_inventory: Dict[str, ItemData] = {
    "Progressive Inventory Space": ItemData(base_item_id + 54, True),
    "Progressive Short Capacity": ItemData(base_item_id + 55, True),
}

# event items here
event_item_table: Dict[str, ItemData] = {
    "Gold Trophy: Pixem": ItemData(None, True),
    "Gold Trophy: Mr. Zip It": ItemData(None, True),
    "Gold Trophy: Wenbill": ItemData(None, True),
    "Gold Trophy: Holmit Miskie": ItemData(None, True),
    "Gold Trophy: Nuria Voll": ItemData(None, True),
    "Gold Trophy: Rep. Hoddle": ItemData(None, True),
    "Gold Trophy: B'ho Maximum": ItemData(None, True),
    "Gold Trophy: Fulds": ItemData(None, True),
    "Gold Trophy: Avett Clime": ItemData(None, True),
    "Gold Trophy: Citizen Grumble": ItemData(None, True),
    "Gold Trophy: Wengrave Shup": ItemData(None, True),
    "Gold Trophy: xX_Terror23_Xx": ItemData(None, True),
    "Gold Trophy: Wenbill's Nightmare": ItemData(None, True),
    "Gold Trophy: Grob Olk": ItemData(None, True),
}

# -------------------
item_table = {
    **item_table_filler,
    **item_table_bureaucracy,
    **item_table_campaigns,
    **item_table_planets,
    **item_table_consultants,
    **item_table_traps,
    **item_table_helpers,
    **item_table_inventory,
    **event_item_table,
}

group_fillers = {"fillers": item_table_filler.keys()}
group_bureaucracy = {"bureaucracy": item_table_bureaucracy.keys()}
group_campaigns = {"campaigns": item_table_campaigns.keys()}
group_planets = {"planets": item_table_planets.keys()}
group_consultants = {"consultants": item_table_consultants.keys()}
group_traps = {"traps": item_table_traps.keys()}
group_helpers = {"helpers": item_table_helpers.keys()}
group_inventory = {"inventory": item_table_inventory.keys()}


item_name_groups = {
    **group_fillers,
    **group_bureaucracy,
    **group_campaigns,
    **group_planets,
    **group_consultants,
    **group_traps,
    **group_helpers,
    **group_inventory,
}

# learn more about what this section did to figure out if an analogue is needed
# -----------------------------------------------
class SWBTSItem(Item):
    game = "Space Warlord Baby Trading Simulator"

    def __init__(self, name, player: int = None):
        item_data = item_table[name]
        if item_data.progression:
            itemClass = ItemClassification.progression
        elif item_data.trap:
            itemClass = ItemClassification.trap
        else:
            itemClass = ItemClassification.filler

        super(SWBTSItem, self).__init__(
            name,
            itemClass,
            item_data.code, player
        )

    def is_progression(self) -> bool:
        return self.classification == ItemClassification.progression


def get_random_filler_item_name(world: "SWBTSAP") -> str:
    return world.random.choice(list(item_table_filler.keys()))
    
def create_all_items(self) -> None:
    itempool: list[Item] = []

    # Fill campaign unlock items
    for name, data in item_table_campaigns.items():
        item = SWBTSItem(name, self.player)
        itempool.append(item)

    # Fill planet unlock items
    if self.options.planetsanity:
        for name, data in item_table_planets.items():
            item = SWBTSItem(name, self.player)
            itempool.append(item)

    # Fill consultant unlock items
    if self.options.consultantsanity:
        for name, data in item_table_consultants.items():
            item = SWBTSItem(name, self.player)
            itempool.append(item)

    # Fill inventory upgrade items
    for name, data in item_table_inventory.items():
        if name == "Progressive Inventory Space":
            for _ in range(9):
                itempool.append(SWBTSItem(name, self.player))
        if name == "Progressive Short Capacity":
            for _ in range(29):
                itempool.append(SWBTSItem(name, self.player))

    # Create filler items
    number_of_items = len(itempool)
    number_of_unfilled_locations = len(self.multiworld.get_unfilled_locations(self.player))
    needed_number_of_filler_items = number_of_unfilled_locations - number_of_items

    # Get the percentage of each filler type and compute the needed quantity
    bureaucracy_percentage = self.options.filler_bureaucracy_percentage
    trap_percentage = self.options.filler_trap_percentage
    helper_percentage = self.options.filler_helper_percentage

    total_percentage = bureaucracy_percentage + trap_percentage + helper_percentage
    if total_percentage < 100:
        credit_percentage = 100 - total_percentage
    else:
        credit_percentage = 0

    total_percentage = total_percentage + credit_percentage
    correction = 100/total_percentage

    bureaucracies_needed = int(needed_number_of_filler_items * bureaucracy_percentage * correction / 100)
    traps_needed = int(needed_number_of_filler_items * trap_percentage * correction / 100)
    helpers_needed = int(needed_number_of_filler_items * helper_percentage * correction / 100)
    # Fill the varying credit amounts with appropriate weights
    c5000_fillers_needed = int(needed_number_of_filler_items * credit_percentage * 2 * correction / 100 / 100)
    c2500_fillers_needed = int(needed_number_of_filler_items * credit_percentage * 3 * correction / 100 / 100)
    c1000_fillers_needed = int(needed_number_of_filler_items * credit_percentage * 5 * correction / 100 / 100)
    c500_fillers_needed = int(needed_number_of_filler_items * credit_percentage * 10 * correction / 100 / 100)
    c250_fillers_needed = int(needed_number_of_filler_items * credit_percentage * 10 * correction / 100 / 100)
    c100_fillers_needed = int(needed_number_of_filler_items * credit_percentage * 20 * correction / 100 / 100)
    c75_fillers_needed = int(needed_number_of_filler_items * credit_percentage * 20 * correction / 100 / 100)
    c25_fillers_needed = needed_number_of_filler_items - bureaucracies_needed - traps_needed - helpers_needed \
            - c5000_fillers_needed - c2500_fillers_needed - c1000_fillers_needed - c500_fillers_needed \
            - c250_fillers_needed - c100_fillers_needed - c75_fillers_needed

    for _ in range(0,bureaucracies_needed):
        item = SWBTSItem(self.random.choice(list(item_table_bureaucracy.keys())), self.player)
        itempool.append(item)
    for _ in range(0,traps_needed):
        item = SWBTSItem(self.random.choice(list(item_table_traps.keys())), self.player)
        itempool.append(item)
    for _ in range(0,helpers_needed):
        item = SWBTSItem(self.random.choice(list(item_table_helpers.keys())), self.player)
        itempool.append(item)
    for _ in range(0, c25_fillers_needed):
        item = SWBTSItem("Coffee Reimbursement (25 Credits)", self.player)
        itempool.append(item)
    for _ in range(0, c75_fillers_needed):
        item = SWBTSItem("Expense Report (75 Credits)", self.player)
        itempool.append(item)
    for _ in range(0, c100_fillers_needed):
        item = SWBTSItem("Spaceship Parking Validation (100 Credits)", self.player)
        itempool.append(item)
    for _ in range(0, c250_fillers_needed):
        item = SWBTSItem("Pocket Change (250 Credits)", self.player)
        itempool.append(item)
    for _ in range(0, c500_fillers_needed):
        item = SWBTSItem("Found Credits (500 Credits)", self.player)
        itempool.append(item)
    for _ in range(0, c1000_fillers_needed):
        item = SWBTSItem("Tax Refund (1,000 Credits)", self.player)
        itempool.append(item)
    for _ in range(0, c2500_fillers_needed):
        item = SWBTSItem("Corporate Subsidy (2,500 Credits)", self.player)
        itempool.append(item)
    for _ in range(0, c5000_fillers_needed):
        item = SWBTSItem("Bank Heist (5,000 Credits)", self.player)
        itempool.append(item)

    # itempool += [self.create_filler() for _ in range(needed_number_of_filler_items)]
    self.multiworld.itempool += itempool