from BaseClasses import Location
from typing import TYPE_CHECKING
from .LifeEventData import life_events
if TYPE_CHECKING:
    from .World import SWBTSAP

# ---------------------
# Lists of all locations. If adding new locations, start by creating a table here
location_table_planets = {
    "Visit Planet: AOR286-4": 1,
    "Visit Planet: Cantor Vantis": 2,
    "Visit Planet: Gooble Gibby": 3,
    "Visit Planet: Infernus Axion": 4,
    "Visit Planet: MONTO CLASSICA MXV": 5,
    "Visit Planet: Rimos-7": 6,
    "Visit Planet: Sequa Lux": 7,
}

location_table_consultants = {
    "Hire Consultant: Representative Bobbo": 8,
    "Hire Consultant: Chad Shakespeare": 9,
    "Hire Consultant: Arbiter Filigree": 10,
    "Hire Consultant: Frickin' Redacted": 11,
    "Hire Consultant: Confused Jampus": 12,
    "Hire Consultant: Economic Assessor Lorton": 13,
    "Hire Consultant: Farmer Popkin": 14,
    "Hire Consultant: Soup Starstream": 15,
    "Hire Consultant: SWARM BABY LOVE FOREVER": 16,
    "Hire Consultant: Weaver": 17,
    "Hire Consultant: Woohoo Charlie": 18,
    "Hire Consultant: Thought Leader Yugon": 19,
    "Hire Consultant: Ex-Cultist Nilla": 20,
}

location_table_species = {
    "Trade Species: Fuzz": 21,
    "Trade Species: Gel": 22,
    "Trade Species: Greyling": 23,
    "Trade Species: Insectoid": 24,
    "Trade Species: Tentaculoid": 25,
    "Trade Species: Flatwing": 26,
    "Trade Species: Organic": 27,
    "Trade Species: Robot": 28,
    "Trade Species: Igneous": 29,
}

location_table_wealth = {
    "Wealth: Earn 10000 Credits": 30,
    "Wealth: Earn 100000 Credits": 31,
    "Wealth: Earn 1000000 Credits": 32,
    "Wealth: Earn 10000000 Credits": 33,
    "Wealth: Earn 100000000 Credits": 34,
    "Wealth: Earn 1000000000 Credits": 35,
    "Go Bankrupt": 36,
    "Day Profit: First Profitable Day": 37,
    "Day Profit: Double Your Wealth": 38,
    "Day Profit: Triple Your Wealth": 39,
    "Day Profit: Quintuple Your Wealth": 40,
}

location_table_trades = {
    "Trade Profit: Earn 1000 Credits": 41,
    "Trade Profit: Earn 10000 Credits": 42,
    "Trade Profit: Earn 100000 Credits": 43,
    "Trade Loss: Lose 1000 Credits": 44,
    "Trade Loss: Lose 10000 Credits": 45,
    "Trade Loss: Lose 100000 Credits": 46,
}

campaign_data = {
    "DEMO CAMPAIGN 1": ("Pixem", 4),
    "DEMO CAMPAIGN 2": ("Mr. Zip It", 7),
    "CAMPAIGNB": ("Wenbill", 6),
    "CAMPAIGNC": ("Holmit Miskie", 8),
    "CAMPAIGND": ("Nuria Voll", 7),
    "CAMPAIGNE": ("Rep. Hoddle", 8),
    "CAMPAIGNF": ("Grob Olk", 7),
    "CAMPAIGNG": ("B'ho Maximum", 7),
    "CAMPAIGNH": ("Fulds", 8),
    "CAMPAIGNI": ("Wengrave Shup", 10),
    "CAMPAIGNJ": ("Avett Clime", 7),
    "CAMPAIGNK": ("xX_Terror23_Xx", 5),
    "CAMPAIGNL": ("Citizen Grumble", 9),
    "CAMPAIGNM": ("Wenbill's Nightmare", 10),
}

location_id_index = 47
location_table_campaigns = {}

for _, (name, days) in campaign_data.items():
    for day in range(1, days):
        location_table_campaigns[f"Complete Day {day} ({name})"] = location_id_index
        location_id_index += 1

    location_table_campaigns.update({
        f"Win Campaign ({name})": location_id_index,
        f"Bronze Trophy ({name})": location_id_index + 1,
        f"Silver Trophy ({name})": location_id_index + 2,
        f"Gold Trophy ({name})": location_id_index + 3,
    })
    location_id_index += 4


def build_life_event_locations(start_id: int) -> dict:
    locations = {}
    current_id = start_id

    for name in life_events:
        locations[f"See Life Event: {name}"] = current_id
        current_id += 1

    return locations

location_table_life_events = build_life_event_locations(location_id_index)

# ---------------------
def give_all_locations_table() -> dict:
    return {
        **location_table_planets,
        **location_table_consultants,
        **location_table_species,
        **location_table_wealth,
        **location_table_trades,
        **location_table_campaigns,
        **location_table_life_events
    }

def setup_location_table_with_settings(options) -> dict:
    total_table = {}

    total_table.update(location_table_campaigns)
    total_table.update(location_table_wealth)
    total_table.update(location_table_trades)

    if options.planetsanity.value == 1:
        total_table.update(location_table_planets)
    if options.speciessanity.value == 1:
        total_table.update(location_table_species)
    if options.consultantsanity.value == 1:
        total_table.update(location_table_consultants)
    if options.eventsanity.value == 1:
        total_table.update(location_table_life_events)

    return total_table

# ---------------------

group_planets = {"planets": location_table_planets.keys()}
group_consultants = {"consultants": location_table_consultants.keys()}
group_species = {"species": location_table_species.keys()}
group_wealth = {"wealth": location_table_wealth.keys()}
group_trades = {"trades": location_table_trades.keys()}
group_campaigns = {"campaigns": location_table_campaigns.keys()}
group_events = {"events": location_table_life_events.keys()}

location_name_groups = {
    **group_planets,
    **group_consultants,
    **group_species,
    **group_wealth,
    **group_trades,
    **group_campaigns,
    **group_events,
}

class SWBTSLocation(Location):
    game: str = "Space Warlord Baby Trading Simulator"


def create_all_locations(world: "SWBTSAP") -> None:
    create_regular_locations(world)
    create_events(world)

def create_regular_locations(world: "SWBTSAP") -> None:
    for name, address in setup_location_table_with_settings(world.options).items():
        # Campaign location handling
        for _, (campaign_name, data) in campaign_data.items():
            if f"({campaign_name})" in name:
                region = world.get_region(f"{campaign_name} Campaign")
                region.locations.append(SWBTSLocation(world.player, name, address, region))
                break
        # Everything else goes into unlockables
        else:
            region = world.get_region("Unlockables")
            region.locations.append(SWBTSLocation(world.player, name, address, region))

def create_events(world: SWBTSAP) -> None:
    world.multiworld.get_location("Gold Trophy (Pixem)", world.player).place_locked_item(world.create_event("Gold Trophy: Pixem"))
    world.multiworld.get_location("Gold Trophy (Mr. Zip It)", world.player).place_locked_item(world.create_event("Gold Trophy: Mr. Zip It"))
    world.multiworld.get_location("Gold Trophy (Wenbill)", world.player).place_locked_item(world.create_event("Gold Trophy: Wenbill"))
    world.multiworld.get_location("Gold Trophy (Holmit Miskie)", world.player).place_locked_item(world.create_event("Gold Trophy: Holmit Miskie"))
    world.multiworld.get_location("Gold Trophy (Nuria Voll)", world.player).place_locked_item(world.create_event("Gold Trophy: Nuria Voll"))
    world.multiworld.get_location("Gold Trophy (Rep. Hoddle)", world.player).place_locked_item(world.create_event("Gold Trophy: Rep. Hoddle"))
    world.multiworld.get_location("Gold Trophy (B'ho Maximum)", world.player).place_locked_item(world.create_event("Gold Trophy: B'ho Maximum"))
    world.multiworld.get_location("Gold Trophy (Fulds)", world.player).place_locked_item(world.create_event("Gold Trophy: Fulds"))
    world.multiworld.get_location("Gold Trophy (Avett Clime)", world.player).place_locked_item(world.create_event("Gold Trophy: Avett Clime"))
    world.multiworld.get_location("Gold Trophy (Citizen Grumble)", world.player).place_locked_item(world.create_event("Gold Trophy: Citizen Grumble"))
    world.multiworld.get_location("Gold Trophy (Wengrave Shup)", world.player).place_locked_item(world.create_event("Gold Trophy: Wengrave Shup"))
    world.multiworld.get_location("Gold Trophy (xX_Terror23_Xx)", world.player).place_locked_item(world.create_event("Gold Trophy: xX_Terror23_Xx"))
    world.multiworld.get_location("Gold Trophy (Wenbill's Nightmare)", world.player).place_locked_item(world.create_event("Gold Trophy: Wenbill's Nightmare"))
    world.multiworld.get_location("Gold Trophy (Grob Olk)", world.player).place_locked_item(world.create_event("Gold Trophy: Grob Olk"))