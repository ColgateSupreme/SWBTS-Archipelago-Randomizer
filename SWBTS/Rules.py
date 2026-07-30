from __future__ import annotations

from typing import TYPE_CHECKING

from rule_builder.options import OptionFilter
from rule_builder.rules import Has, HasAll, Rule

from .Options import NumberOfGoldTrophiesRequired
from .Items import event_item_table

if TYPE_CHECKING:
    from .World import SWBTSAP

def _has_enough_trophies(world: SWBTSAP, goal: int):
    count = sum(Has(event_item) for event_item in event_item_table)
    return count >= goal

# ADD RULES HERE ONCE THERE ARE ACTUAL ITEMS
def set_all_rules(world: SWBTSAP) -> None:
    set_all_entrance_rules(world)
    set_all_location_rules(world)
    set_completion_condition(world, NumberOfGoldTrophiesRequired)

def set_all_entrance_rules(world: SWBTSAP) -> None:
    # We've already set our campaign entrance rules in regions.py, but if we add more regions we'll handle that here
    return

def set_all_location_rules(world: SWBTSAP) -> None: 
    # Planet Access Logic
    # Needs the player to have the planet and any one of the characters that can access that planet
    can_access_cantor_vantis = (
        Has("Unlock Planet: Cantor Vantis")
        & (
            Has("Unlock Campaign: Wenbill")
            | Has("Unlock Campaign: Holmit Miskie")
            | Has("Unlock Campaign: Rep. Hoddle")
            | Has("Unlock Campaign: B'ho Maximum")
            | Has("Unlock Campaign: Fulds")
            | Has("Unlock Campaign: Wengrave Shup")
            | Has("Unlock Campaign: Avett Clime")
            | Has("Unlock Campaign: xX_Terror23_Xx")
            | Has("Unlock Campaign: Grob Olk")
            | Has("Unlock Campaign: Wenbill's Nightmare")
        )
    )

    can_access_gooble_gibby = (
        Has("Unlock Planet: Gooble Gibby")
        & (
            Has("Unlock Campaign: Mr. Zip It")
            | Has("Unlock Campaign: Holmit Miskie")
            | Has("Unlock Campaign: Nuria Voll")
            | Has("Unlock Campaign: Rep. Hoddle")
            | Has("Unlock Campaign: B'ho Maximum")
            | Has("Unlock Campaign: Fulds")
            | Has("Unlock Campaign: Wengrave Shup")
            | Has("Unlock Campaign: Avett Clime")
            | Has("Unlock Campaign: Citizen Grumble")
            | Has("Unlock Campaign: Grob Olk")
        )
    )

    can_access_infernus_axion = (
        Has("Unlock Planet: Infernus Axion")
        & (
            Has("Unlock Campaign: Holmit Miskie")
            | Has("Unlock Campaign: Rep. Hoddle")
            | Has("Unlock Campaign: B'ho Maximum")
            | Has("Unlock Campaign: Fulds")
            | Has("Unlock Campaign: Wengrave Shup")
            | Has("Unlock Campaign: Avett Clime")
            | Has("Unlock Campaign: xX_Terror23_Xx")
            | Has("Unlock Campaign: Wenbill's Nightmare")
        )
    )

    can_access_monto_classica_mxv = (
        Has("Unlock Planet: MONTO CLASSICA MXV")
        & (
            Has("Unlock Campaign: Wenbill")
            | Has("Unlock Campaign: Holmit Miskie")
            | Has("Unlock Campaign: Nuria Voll")
            | Has("Unlock Campaign: B'ho Maximum")
            | Has("Unlock Campaign: Fulds")
            | Has("Unlock Campaign: Wengrave Shup")
            | Has("Unlock Campaign: Avett Clime")
            | Has("Unlock Campaign: Citizen Grumble")
            | Has("Unlock Campaign: xX_Terror23_Xx")
            | Has("Unlock Campaign: Grob Olk")
            | Has("Unlock Campaign: Wenbill's Nightmare")
        )
    )

    can_access_rimos_7 = (
        Has("Unlock Planet: Rimos-7")
        & (
            Has("Unlock Campaign: Wenbill")
            | Has("Unlock Campaign: Holmit Miskie")
            | Has("Unlock Campaign: Wengrave Shup")
            | Has("Unlock Campaign: Avett Clime")
            | Has("Unlock Campaign: Citizen Grumble")
            | Has("Unlock Campaign: xX_Terror23_Xx")
            | Has("Unlock Campaign: Grob Olk")
            | Has("Unlock Campaign: Wenbill's Nightmare")
        )
    )

    can_access_sequa_lux = (
        Has("Unlock Planet: Sequa Lux")
        & (
            Has("Unlock Campaign: Mr. Zip It")
            | Has("Unlock Campaign: Wenbill")
            | Has("Unlock Campaign: Nuria Voll")
            | Has("Unlock Campaign: Rep. Hoddle")
            | Has("Unlock Campaign: B'ho Maximum")
            | Has("Unlock Campaign: Fulds")
            | Has("Unlock Campaign: Wengrave Shup")
            | Has("Unlock Campaign: Avett Clime")
            | Has("Unlock Campaign: Citizen Grumble")
            | Has("Unlock Campaign: Grob Olk")
            | Has("Unlock Campaign: Wenbill's Nightmare")
        )
    )

    # Consultant unlock logic
    # Needs the player to have the consultant and any of the characters that can hire them
    can_access_arbiter_filigree = (
        Has("Unlock Consultant: Arbiter Filigree")
        & (
            Has("Unlock Campaign: Mr. Zip It")
            | Has("Unlock Campaign: B'ho Maximum")
            | Has("Unlock Campaign: Citizen Grumble")
            | Has("Unlock Campaign: Wenbill's Nightmare")
        )
    )

    can_access_chad_shakespeare = (
        Has("Unlock Consultant: Chad Shakespeare")
        & (
            Has("Unlock Campaign: Mr. Zip It")
            | Has("Unlock Campaign: Nuria Voll")
            | Has("Unlock Campaign: Rep. Hoddle")
            | Has("Unlock Campaign: Wengrave Shup")
        )
    )

    can_access_confused_jampus = (
        Has("Unlock Consultant: Confused Jampus")
    )

    can_access_economic_assessor_lorton = (
        Has("Unlock Consultant: Economic Assessor Lorton")
        & (
            Has("Unlock Campaign: Rep. Hoddle")
            | Has("Unlock Campaign: B'ho Maximum")
        )
    )

    can_access_ex_cultist_nilla = (
        Has("Unlock Consultant: Ex-Cultist Nilla")
        & (
            Has("Unlock Campaign: B'ho Maximum")
            | Has("Unlock Campaign: Wenbill's Nightmare")
        )
    )

    can_access_farmer_popkin = (
        Has("Unlock Consultant: Farmer Popkin")
    )

    can_access_representative_bobbo = (
        Has("Unlock Consultant: Representative Bobbo")
        & (
            Has("Unlock Campaign: Holmit Miskie")
            | Has("Unlock Campaign: Nuria Voll")
            | Has("Unlock Campaign: B'ho Maximum")
            | Has("Unlock Campaign: xX_Terror23_Xx")
        )
    )

    can_access_soup_starstream = (
        Has("Unlock Consultant: Soup Starstream")
        & (
            Has("Unlock Campaign: Mr. Zip It")
            | Has("Unlock Campaign: Rep. Hoddle")
            | Has("Unlock Campaign: Avett Clime")
            | Has("Unlock Campaign: Wenbill's Nightmare")
        )
    )

    can_access_swarm_baby_love_forever = (
        Has("Unlock Consultant: SWARM BABY LOVE FOREVER")
        & (
            Has("Unlock Campaign: Wenbill")
            | Has("Unlock Campaign: Holmit Miskie")
            | Has("Unlock Campaign: Nuria Voll")
            | Has("Unlock Campaign: Fulds")
            | Has("Unlock Campaign: Wengrave Shup")
            | Has("Unlock Campaign: Wenbill's Nightmare")
        )
    )

    can_access_thought_leader_yugon = (
        Has("Unlock Consultant: Thought Leader Yugon")
        & (
            Has("Unlock Campaign: Nuria Voll")
            | Has("Unlock Campaign: Rep. Hoddle")
            | Has("Unlock Campaign: Fulds")
            | Has("Unlock Campaign: Avett Clime")
            | Has("Unlock Campaign: Citizen Grumble")
        )
    )

    can_access_weaver = (
        Has("Unlock Consultant: Weaver")
        & (
            Has("Unlock Campaign: Holmit Miskie")
            | Has("Unlock Campaign: Rep. Hoddle")
            | Has("Unlock Campaign: Fulds")
            | Has("Unlock Campaign: Wengrave Shup")
            | Has("Unlock Campaign: Avett Clime")
            | Has("Unlock Campaign: Citizen Grumble")
        )
    )

    can_access_woohoo_charlie = (
        Has("Unlock Consultant: Woohoo Charlie")
        & (
            Has("Unlock Campaign: Mr. Zip It")
            | Has("Unlock Campaign: Wenbill")
            | Has("Unlock Campaign: Grob Olk")
            | Has("Unlock Campaign: B'ho Maximum")
            | Has("Unlock Campaign: Fulds")
            | Has("Unlock Campaign: Wenbill's Nightmare")
            | Has("Unlock Campaign: xX_Terror23_Xx")
        )
    )

    # PLANETS
    visit_aor286_4 = world.get_location("Visit Planet: AOR286-4")
    world.set_rule(visit_aor286_4, lambda state: True)

    visit_cantor_vantis = world.get_location("Visit Planet: Cantor Vantis")
    world.set_rule(visit_cantor_vantis, can_access_cantor_vantis)

    visit_gooble_gibby = world.get_location("Visit Planet: Gooble Gibby")
    world.set_rule(visit_gooble_gibby, can_access_gooble_gibby)

    visit_infernus_axion = world.get_location("Visit Planet: Infernus Axion")
    world.set_rule(visit_infernus_axion, can_access_infernus_axion)

    visit_monto_classica_mxv = world.get_location("Visit Planet: MONTO CLASSICA MXV")
    world.set_rule(visit_monto_classica_mxv, can_access_monto_classica_mxv)

    visit_rimos_7 = world.get_location("Visit Planet: Rimos-7")
    world.set_rule(visit_rimos_7, can_access_rimos_7)

    visit_sequa_lux = world.get_location("Visit Planet: Sequa Lux")
    world.set_rule(visit_sequa_lux, can_access_sequa_lux)


    # CONSULTANTS
    hire_representative_bobbo = world.get_location("Hire Consultant: Representative Bobbo")
    world.set_rule(hire_representative_bobbo, can_access_representative_bobbo)

    hire_chad_shakespeare = world.get_location("Hire Consultant: Chad Shakespeare")
    world.set_rule(hire_chad_shakespeare, can_access_chad_shakespeare)

    hire_arbiter_filigree = world.get_location("Hire Consultant: Arbiter Filigree")
    world.set_rule(hire_arbiter_filigree, can_access_arbiter_filigree)

    hire_frickin_redacted = world.get_location("Hire Consultant: Frickin' Redacted")
    # TODO: No campaign access data currently known for Frickin' Redacted (Is this a debug consultant?)

    hire_confused_jampus = world.get_location("Hire Consultant: Confused Jampus")
    world.set_rule(hire_confused_jampus, can_access_confused_jampus)

    hire_economic_assessor_lorton = world.get_location("Hire Consultant: Economic Assessor Lorton")
    world.set_rule(hire_economic_assessor_lorton, can_access_economic_assessor_lorton)

    hire_farmer_popkin = world.get_location("Hire Consultant: Farmer Popkin")
    world.set_rule(hire_farmer_popkin, can_access_farmer_popkin)

    hire_soup_starstream = world.get_location("Hire Consultant: Soup Starstream")
    world.set_rule(hire_soup_starstream, can_access_soup_starstream)

    hire_swarm_baby_love_forever = world.get_location("Hire Consultant: SWARM BABY LOVE FOREVER")
    world.set_rule(hire_swarm_baby_love_forever, can_access_swarm_baby_love_forever)

    hire_weaver = world.get_location("Hire Consultant: Weaver")
    world.set_rule(hire_weaver, can_access_weaver)

    hire_woohoo_charlie = world.get_location("Hire Consultant: Woohoo Charlie")
    world.set_rule(hire_woohoo_charlie, can_access_woohoo_charlie)

    hire_thought_leader_yugon = world.get_location("Hire Consultant: Thought Leader Yugon")
    world.set_rule(hire_thought_leader_yugon, can_access_thought_leader_yugon)

    hire_ex_cultist_nilla = world.get_location("Hire Consultant: Ex-Cultist Nilla")
    world.set_rule(hire_ex_cultist_nilla, can_access_ex_cultist_nilla)

def set_completion_condition(world: SWBTSAP, options: int) -> None:
    world.set_completion_rule(_has_enough_trophies)