from collections.abc import Mapping
from typing import Any

from worlds.AutoWorld import World

from . import Items, Locations, Regions, Rules
from . import Options as swbts_options  # rename due to a name conflict with World.options

class SWBTSAP(World):
    """
    Space Warlord Baby Trading Simulator is a surrealist, absurd intergalactic stock
    trading sim based on trading investments in the hypothetical lives of alien babies.
    """

    game = "Space Warlord Baby Trading Simulator"

    options_dataclass = swbts_options.SWBTSAPOptions
    options: swbts_options.SWBTSAPOptions

    #========ADD THE FUNCTIONS BELOW========
    location_name_to_id = Locations.give_all_locations_table()
    item_name_to_id = {
        name: data.code
        for name, data in Items.item_table.items()
    }
    #========ADD THE FUNCTIONS ABOVE=========

    origin_region_name = "Menu"

    def create_regions(self) -> None:
        Regions.create_and_connect_regions(self)
        Locations.create_all_locations(self)

    def set_rules(self) -> None:
        Rules.set_all_rules(self)

    def create_items(self) -> None:
        Items.create_all_items(self)


    def create_item(self, name: str):
        return Items.SWBTSItem(name, self.player)
    def get_filler_item_name(self) -> str:
        return Items.get_random_filler_item_name(self)

    # There may be data that the game client will need to modify the behavior of the game.
    # This is what slot_data exists for. Upon every client connection, the slot's slot_data is sent to the client.
    # slot_data is just a dictionary using basic types, that will be converted to json when sent to the client.
    def fill_slot_data(self) -> Mapping[str, Any]:
        # If you need access to the player's chosen options on the client side, there is a helper for that.
        return self.options.as_dict(
            "deathlink",
            "speciessanity",
            "planetsanity",
            "consultantsanity",
            "eventsanity",
            "numberofgoldtrophiesrequired",
        )
