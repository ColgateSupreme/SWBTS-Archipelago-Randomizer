from __future__ import annotations
from typing import TYPE_CHECKING
from BaseClasses import Entrance, Region
from .Locations import campaign_data

if TYPE_CHECKING:
    from .World import SWBTSAP

Campaigns = []
for _, (name, days) in campaign_data.items():
    Campaigns.append(f"{name} Campaign")

def create_and_connect_regions(world: SWBTSAP) -> None:
    create_all_regions(world)
    connect_regions(world)

def create_all_regions(world: SWBTSAP) -> None:
    menu = Region("Menu", world.player, world.multiworld)
    unlockables = Region("Unlockables", world.player, world.multiworld)
    regions = [menu, unlockables]

    for campaign in Campaigns:
        campaignRegion = Region(campaign, world.player, world.multiworld)
        regions.append(campaignRegion)

    world.multiworld.regions += regions

def connect_regions(world: SWBTSAP) -> None:
    menu = world.get_region("Menu")
    unlockables = world.get_region("Unlockables")

    menu.connect(unlockables, "Menu to Unlockables")

    for campaign in Campaigns:
        campaign_region = world.get_region(campaign)
        if campaign == "Pixem Campaign":
            menu.connect(campaign_region, f"Unlock {campaign}")
        else:
            menu.connect(
                campaign_region, 
                f"Unlock {campaign}", 
                lambda state, c=campaign:
                    state.has(f"Unlock Campaign: {c.removesuffix(' Campaign')}", world.player)
            )