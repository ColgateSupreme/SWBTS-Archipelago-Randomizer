from __future__ import annotations

from typing import TYPE_CHECKING

from rule_builder.options import OptionFilter
from rule_builder.rules import Has, HasAll, HasFromListUnique, Rule, True_

from .Items import event_item_table

if TYPE_CHECKING:
    from .World import SWBTSAP

def _has_enough_trophies(world: SWBTSAP, goal: int):
    event_item_list = tuple(event_item_table.keys())
    return HasFromListUnique(*event_item_list, count=goal)

# ADD RULES HERE ONCE THERE ARE ACTUAL ITEMS
def set_all_rules(world: SWBTSAP) -> None:
    set_all_entrance_rules(world)
    set_all_location_rules(world)
    set_completion_condition(world, world.options.numberofgoldtrophiesrequired.value)

def set_all_entrance_rules(world: SWBTSAP) -> None:
    # We've already set our campaign entrance rules in regions.py, but if we add more regions we'll handle that here
    return

def set_all_location_rules(world: SWBTSAP) -> None: 
    
    # Planet Access Logic
    # Needs the player to have the planet and any one of the characters that can access that planet
    can_access_cantor_vantis = (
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
    if world.options.planetsanity.value == 1:
        can_access_cantor_vantis &= Has("Unlock Planet: Cantor Vantis")

    can_access_gooble_gibby = (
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
    if world.options.planetsanity.value == 1:
        can_access_gooble_gibby &= Has("Unlock Planet: Gooble Gibby")

    can_access_infernus_axion = (
            Has("Unlock Campaign: Holmit Miskie")
            | Has("Unlock Campaign: Rep. Hoddle")
            | Has("Unlock Campaign: B'ho Maximum")
            | Has("Unlock Campaign: Fulds")
            | Has("Unlock Campaign: Wengrave Shup")
            | Has("Unlock Campaign: Avett Clime")
            | Has("Unlock Campaign: xX_Terror23_Xx")
            | Has("Unlock Campaign: Wenbill's Nightmare")
        )
    if world.options.planetsanity.value == 1:
        can_access_infernus_axion &= Has("Unlock Planet: Infernus Axion")

    can_access_monto_classica_mxv = (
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
    if world.options.planetsanity.value == 1:
        can_access_monto_classica_mxv &= Has("Unlock Planet: MONTO CLASSICA MXV")

    can_access_rimos_7 = (
            Has("Unlock Campaign: Wenbill")
            | Has("Unlock Campaign: Holmit Miskie")
            | Has("Unlock Campaign: Wengrave Shup")
            | Has("Unlock Campaign: Avett Clime")
            | Has("Unlock Campaign: Citizen Grumble")
            | Has("Unlock Campaign: xX_Terror23_Xx")
            | Has("Unlock Campaign: Grob Olk")
            | Has("Unlock Campaign: Wenbill's Nightmare")
        )
    if world.options.planetsanity.value == 1:
        can_access_rimos_7 &= Has("Unlock Planet: Rimos-7")

    can_access_sequa_lux = (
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
    if world.options.planetsanity.value == 1:
        can_access_sequa_lux &= Has("Unlock Planet: Sequa Lux")

    # Campaign Access Logic
    # Needs the player to have any one of the planets that can access that campaign (so they can actually start a day)
    can_play_mr_zip_it = Has("Unlock Campaign: Mr. Zip It") 
    if world.options.planetsanity.value == 1:
        can_play_mr_zip_it &= (
            Has("Unlock Planet: Gooble Gibby")
            | Has("Unlock Planet: Sequa Lux")
        )

    can_play_wenbill = Has("Unlock Campaign: Wenbill")
    if world.options.planetsanity.value == 1:
        can_play_wenbill &= (
            Has("Unlock Planet: Cantor Vantis")
            | Has("Unlock Planet: MONTO CLASSICA MXV")
            | Has("Unlock Planet: Rimos-7")
            | Has("Unlock Planet: Sequa Lux")
        )

    can_play_holmit_miskie = Has("Unlock Campaign: Holmit Miskie")
    if world.options.planetsanity.value == 1:
        can_play_holmit_miskie &= (
            Has("Unlock Planet: Cantor Vantis")
            | Has("Unlock Planet: Gooble Gibby")
            | Has("Unlock Planet: Infernus Axion")
            | Has("Unlock Planet: MONTO CLASSICA MXV")
            | Has("Unlock Planet: Rimos-7")
        )

    can_play_nuria_voll = Has("Unlock Campaign: Nuria Voll")
    if world.options.planetsanity.value == 1:
        can_play_nuria_voll &= (
            Has("Unlock Planet: Gooble Gibby")
            | Has("Unlock Planet: MONTO CLASSICA MXV")
            | Has("Unlock Planet: Sequa Lux")
        )

    can_play_rep_hoddle = Has("Unlock Campaign: Rep. Hoddle")
    if world.options.planetsanity.value == 1:
        can_play_rep_hoddle &= (
            Has("Unlock Planet: Cantor Vantis")
            | Has("Unlock Planet: Gooble Gibby")
            | Has("Unlock Planet: Infernus Axion")
            | Has("Unlock Planet: Sequa Lux")
        )

    can_play_bho_maximum = Has("Unlock Campaign: B'ho Maximum")
    if world.options.planetsanity.value == 1:
        can_play_bho_maximum &= (
            Has("Unlock Planet: Cantor Vantis")
            | Has("Unlock Planet: Gooble Gibby")
            | Has("Unlock Planet: Infernus Axion")
            | Has("Unlock Planet: MONTO CLASSICA MXV")
            | Has("Unlock Planet: Sequa Lux")
        )

    can_play_fulds = Has("Unlock Campaign: Fulds")
    if world.options.planetsanity.value == 1:
        can_play_fulds &= (
            Has("Unlock Planet: Cantor Vantis")
            | Has("Unlock Planet: Gooble Gibby")
            | Has("Unlock Planet: Infernus Axion")
            | Has("Unlock Planet: MONTO CLASSICA MXV")
            | Has("Unlock Planet: Sequa Lux")
        )

    can_play_avett_clime = Has("Unlock Campaign: Avett Clime")
    if world.options.planetsanity.value == 1:
        can_play_avett_clime &= (
            Has("Unlock Planet: Cantor Vantis")
            | Has("Unlock Planet: Gooble Gibby")
            | Has("Unlock Planet: Infernus Axion")
            | Has("Unlock Planet: MONTO CLASSICA MXV")
            | Has("Unlock Planet: Rimos-7")
            | Has("Unlock Planet: Sequa Lux")
        )

    can_play_citizen_grumble = Has("Unlock Campaign: Citizen Grumble")
    if world.options.planetsanity.value == 1:
        can_play_citizen_grumble &= (
            Has("Unlock Planet: Gooble Gibby")
            | Has("Unlock Planet: MONTO CLASSICA MXV")
            | Has("Unlock Planet: Rimos-7")
            | Has("Unlock Planet: Sequa Lux")
        )

    can_play_wengrave_shup = Has("Unlock Campaign: Wengrave Shup")
    if world.options.planetsanity.value == 1:
        can_play_wengrave_shup &= (
            Has("Unlock Planet: Cantor Vantis")
            | Has("Unlock Planet: Gooble Gibby")
            | Has("Unlock Planet: Infernus Axion")
            | Has("Unlock Planet: MONTO CLASSICA MXV")
            | Has("Unlock Planet: Rimos-7")
            | Has("Unlock Planet: Sequa Lux")
        )

    can_play_xx_terror23_xx = Has("Unlock Campaign: xX_Terror23_Xx")
    if world.options.planetsanity.value == 1:
        can_play_xx_terror23_xx &= (
            Has("Unlock Planet: Cantor Vantis")
            | Has("Unlock Planet: Infernus Axion")
            | Has("Unlock Planet: MONTO CLASSICA MXV")
            | Has("Unlock Planet: Rimos-7")
        )

    can_play_wenbills_nightmare = Has("Unlock Campaign: Wenbill's Nightmare")
    if world.options.planetsanity.value == 1:
        can_play_wenbills_nightmare &= (
            Has("Unlock Planet: Cantor Vantis")
            | Has("Unlock Planet: Infernus Axion")
            | Has("Unlock Planet: MONTO CLASSICA MXV")
            | Has("Unlock Planet: Rimos-7")
            | Has("Unlock Planet: Sequa Lux")
        )

    can_play_grob_olk = Has("Unlock Campaign: Grob Olk")
    if world.options.planetsanity.value == 1:
        can_play_grob_olk &= (
            Has("Unlock Planet: Cantor Vantis")
            | Has("Unlock Planet: Gooble Gibby")
            | Has("Unlock Planet: MONTO CLASSICA MXV")
            | Has("Unlock Planet: Rimos-7")
            | Has("Unlock Planet: Sequa Lux")
        )


    # Consultant unlock logic
    # Needs the player to have the consultant and any of the characters that can hire them

    can_access_arbiter_filigree = (
        Has("Unlock Consultant: Arbiter Filigree")
        & (
            can_play_mr_zip_it
            | can_play_bho_maximum
            | can_play_citizen_grumble
            | can_play_wenbills_nightmare
        )
    )
    can_access_chad_shakespeare = (
        Has("Unlock Consultant: Chad Shakespeare")
        & (
            can_play_mr_zip_it
            | can_play_nuria_voll
            | can_play_rep_hoddle
            | can_play_wengrave_shup
        )
    )
    can_access_confused_jampus = (
        Has("Unlock Consultant: Confused Jampus")
    )
    can_access_economic_assessor_lorton = (
        Has("Unlock Consultant: Economic Assessor Lorton")
        & (
            can_play_rep_hoddle
            | can_play_bho_maximum
        )
    )
    can_access_ex_cultist_nilla = (
        Has("Unlock Consultant: Ex-Cultist Nilla")
        & (
            can_play_bho_maximum
            | can_play_wenbills_nightmare
        )
    )
    can_access_farmer_popkin = (
        Has("Unlock Consultant: Farmer Popkin")
    )
    can_access_representative_bobbo = (
        Has("Unlock Consultant: Representative Bobbo")
        & (
            can_play_holmit_miskie
            | can_play_nuria_voll
            | can_play_bho_maximum
            | can_play_xx_terror23_xx
        )
    )
    can_access_soup_starstream = (
        Has("Unlock Consultant: Soup Starstream")
        & (
            can_play_mr_zip_it
            | can_play_rep_hoddle
            | can_play_avett_clime
            | can_play_wenbills_nightmare
        )
    )
    can_access_swarm_baby_love_forever = (
        Has("Unlock Consultant: SWARM BABY LOVE FOREVER")
        & (
            can_play_wenbill
            | can_play_holmit_miskie
            | can_play_nuria_voll
            | can_play_fulds
            | can_play_wengrave_shup
            | can_play_wenbills_nightmare
        )
    )
    can_access_thought_leader_yugon = (
        Has("Unlock Consultant: Thought Leader Yugon")
        & (
            can_play_nuria_voll
            | can_play_rep_hoddle
            | can_play_fulds
            | can_play_avett_clime
            | can_play_citizen_grumble
        )
    )
    can_access_weaver = (
        Has("Unlock Consultant: Weaver")
        & (
            can_play_holmit_miskie
            | can_play_rep_hoddle
            | can_play_fulds
            | can_play_wengrave_shup
            | can_play_avett_clime
            | can_play_citizen_grumble
        )
    )
    can_access_woohoo_charlie = (
        Has("Unlock Consultant: Woohoo Charlie")
        & (
            can_play_mr_zip_it
            | can_play_wenbill
            | can_play_grob_olk
            | can_play_bho_maximum
            | can_play_fulds
            | can_play_wenbills_nightmare
            | can_play_xx_terror23_xx
        )
    )

    # Species Access Logic
    # Requires access to the planets which house those species
    can_access_fuzzy_species = (can_access_gooble_gibby | can_access_monto_classica_mxv | can_access_rimos_7)
    can_access_insectoid_species = True_()
    can_access_robot_species = (can_access_rimos_7 | can_access_sequa_lux | can_access_cantor_vantis)
    can_access_gelatinous_species = (can_access_rimos_7 | can_access_sequa_lux | can_access_cantor_vantis)
    can_access_monster_species = (can_access_monto_classica_mxv)
    can_access_rock_species = (can_access_infernus_axion)
    can_access_pancake_species = (can_access_rimos_7 | can_access_sequa_lux | can_access_cantor_vantis)
    can_access_grey_species = (can_access_gooble_gibby | can_access_rimos_7 | can_access_cantor_vantis)
    can_access_plant_species = True_()

    # APPLY LOGIC TO PLANETS
    if world.options.planetsanity.value == 1:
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


    # APPLY LOGIC TO CONSULTANTS
    if world.options.consultantsanity.value == 1:
        hire_representative_bobbo = world.get_location("Hire Consultant: Representative Bobbo")
        world.set_rule(hire_representative_bobbo, can_access_representative_bobbo)

        hire_chad_shakespeare = world.get_location("Hire Consultant: Chad Shakespeare")
        world.set_rule(hire_chad_shakespeare, can_access_chad_shakespeare)

        hire_arbiter_filigree = world.get_location("Hire Consultant: Arbiter Filigree")
        world.set_rule(hire_arbiter_filigree, can_access_arbiter_filigree)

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

    # APPLY LOGIC TO WEALTH and TRADES
    earn_10000_credits = world.get_location("Wealth: Earn 10000 Credits") #10,000 credits
    world.set_rule(earn_10000_credits, Has("Progressive Inventory Space"))

    earn_100000_credits = world.get_location("Wealth: Earn 100000 Credits") #100,000 credits
    world.set_rule(earn_100000_credits, Has("Progressive Inventory Space", count=3) | can_play_wengrave_shup \
    | can_play_xx_terror23_xx)

    earn_1000000_credits = world.get_location("Wealth: Earn 1000000 Credits") #1,000,000 credits
    world.set_rule(earn_1000000_credits, Has("Progressive Inventory Space", count=5) | can_play_wengrave_shup \
    | can_play_xx_terror23_xx)

    earn_10000000_credits = world.get_location("Wealth: Earn 10000000 Credits") #10,000,000 credits
    world.set_rule(earn_10000000_credits, Has("Progressive Inventory Space", count=7) | can_play_xx_terror23_xx)

    earn_100000000_credits = world.get_location("Wealth: Earn 100000000 Credits") #100,000,000 credits
    world.set_rule(earn_100000000_credits, Has("Progressive Inventory Space", count=9) | can_play_wengrave_shup \
    | can_play_xx_terror23_xx)

    earn_1000000000_credits = world.get_location("Wealth: Earn 1000000000 Credits") #1,000,000,000 credits
    world.set_rule(earn_1000000000_credits, Has("Progressive Inventory Space", count=9) | can_play_wengrave_shup \
    | can_play_xx_terror23_xx)

    profit_1000_credits = world.get_location("Trade Profit: Earn 1000 Credits") #1,000 credits
    world.set_rule(profit_1000_credits, Has("Progressive Inventory Space", count=2))

    lose_1000_credits = world.get_location("Trade Loss: Lose 1000 Credits") #1,000 credits
    world.set_rule(lose_1000_credits, Has("Progressive Inventory Space", count=2))

    profit_10000_credits = world.get_location("Trade Profit: Earn 10000 Credits") #10,000 credits
    world.set_rule(profit_10000_credits, Has("Progressive Inventory Space", count=5) | can_play_rep_hoddle \
    | can_play_wengrave_shup | can_play_xx_terror23_xx)

    lose_10000_credits = world.get_location("Trade Loss: Lose 10000 Credits") #10,000 credits
    world.set_rule(lose_10000_credits, Has("Progressive Inventory Space", count=5) | can_play_wengrave_shup \
    | can_play_xx_terror23_xx)

    profit_100000_credits = world.get_location("Trade Profit: Earn 100000 Credits") #100,000 credits
    world.set_rule(profit_100000_credits, Has("Progressive Inventory Space", count=9) | can_play_wengrave_shup \
    | can_play_xx_terror23_xx)

    lose_100000_credits = world.get_location("Trade Loss: Lose 100000 Credits") #100,000 credits
    world.set_rule(lose_100000_credits, Has("Progressive Inventory Space", count=9) | can_play_wengrave_shup \
    | can_play_xx_terror23_xx)

    
    # APPLY LOGIC TO SPECIES
    if world.options.speciessanity.value == 1:
        trade_fuzz = world.get_location("Trade Species: Fuzz")
        world.set_rule(trade_fuzz, can_access_fuzzy_species)

        trade_gel = world.get_location("Trade Species: Gel")
        world.set_rule(trade_gel, can_access_gelatinous_species)

        trade_greyling = world.get_location("Trade Species: Greyling")
        world.set_rule(trade_greyling, can_access_grey_species)

        trade_insectoid = world.get_location("Trade Species: Insectoid")
        world.set_rule(trade_insectoid, can_access_insectoid_species)

        trade_tentaculoid = world.get_location("Trade Species: Tentaculoid")
        world.set_rule(trade_tentaculoid, can_access_monster_species)

        trade_flatwing = world.get_location("Trade Species: Flatwing")
        world.set_rule(trade_flatwing, can_access_pancake_species)

        trade_organic = world.get_location("Trade Species: Organic")
        world.set_rule(trade_organic, can_access_plant_species)

        trade_robot = world.get_location("Trade Species: Robot")
        world.set_rule(trade_robot, can_access_robot_species)

        trade_igneous = world.get_location("Trade Species: Igneous")
        world.set_rule(trade_igneous, can_access_rock_species)

    # ==========Event rules==========
    # Set the rules for each of the gold trophies, which require the player to have unlocked the campaign, its planets, and have enough inventory to make profit
    event_gold_trophy_pixem = world.multiworld.get_location("Pixem Gold Trophy", world.player)
    world.set_rule(event_gold_trophy_pixem, Has("Progressive Inventory Space", count=1))

    event_gold_trophy_mr_zip_it = world.multiworld.get_location("Mr. Zip It Gold Trophy", world.player)
    world.set_rule(event_gold_trophy_mr_zip_it, Has("Progressive Inventory Space", count=3) \
    & Has("Progressive Short Capacity", count=3) & can_play_mr_zip_it)

    event_gold_trophy_wenbill = world.multiworld.get_location("Wenbill Gold Trophy", world.player)
    world.set_rule(event_gold_trophy_wenbill, Has("Progressive Inventory Space", count=5) \
    & Has("Progressive Short Capacity", count=5) & can_play_wenbill)

    event_gold_trophy_holmit_miskie = world.multiworld.get_location("Holmit Miskie Gold Trophy", world.player)
    world.set_rule(event_gold_trophy_holmit_miskie, Has("Progressive Inventory Space", count=1) \
    & Has("Progressive Short Capacity", count=3) & can_play_holmit_miskie)

    event_gold_trophy_nuria_voll = world.multiworld.get_location("Nuria Voll Gold Trophy", world.player)
    world.set_rule(event_gold_trophy_nuria_voll, Has("Progressive Inventory Space", count=1) \
    & Has("Progressive Short Capacity", count=5) & can_play_nuria_voll)

    event_gold_trophy_rep_hoddle = world.multiworld.get_location("Rep. Hoddle Gold Trophy", world.player)
    world.set_rule(event_gold_trophy_rep_hoddle, Has("Progressive Inventory Space", count=5) \
    & Has("Progressive Short Capacity", count=5) & can_play_rep_hoddle)

    event_gold_trophy_bho_maximum = world.multiworld.get_location("B'ho Maximum Gold Trophy", world.player)
    world.set_rule(event_gold_trophy_bho_maximum, Has("Progressive Inventory Space", count=3) \
    & Has("Progressive Short Capacity", count=6) & can_play_bho_maximum)

    event_gold_trophy_fulds = world.multiworld.get_location("Fulds Gold Trophy", world.player)
    world.set_rule(event_gold_trophy_fulds, Has("Progressive Inventory Space", count=3) \
    & Has("Progressive Short Capacity", count=5) & can_play_fulds)

    event_gold_trophy_avett_clime = world.multiworld.get_location("Avett Clime Gold Trophy", world.player)
    world.set_rule(event_gold_trophy_avett_clime, Has("Progressive Inventory Space", count=5) \
    & Has("Progressive Short Capacity", count=8) & can_play_avett_clime)

    event_gold_trophy_citizen_grumble = world.multiworld.get_location("Citizen Grumble Gold Trophy", world.player)
    world.set_rule(event_gold_trophy_citizen_grumble, Has("Progressive Inventory Space", count=5) \
    & Has("Progressive Short Capacity", count=5) & can_play_citizen_grumble)

    event_gold_trophy_wengrave_shup = world.multiworld.get_location("Wengrave Shup Gold Trophy", world.player)
    world.set_rule(event_gold_trophy_wengrave_shup, Has("Progressive Inventory Space", count=9) \
    & Has("Progressive Short Capacity", count=15) & can_play_wengrave_shup)

    event_gold_trophy_xx_terror23_xx = world.multiworld.get_location("xX_Terror23_Xx Gold Trophy", world.player)
    world.set_rule(event_gold_trophy_xx_terror23_xx, Has("Progressive Inventory Space", count=6) \
    & Has("Progressive Short Capacity", count=15) & can_play_xx_terror23_xx)

    event_gold_trophy_wenbills_nightmare = world.multiworld.get_location("Wenbill's Nightmare Gold Trophy", world.player)
    world.set_rule(event_gold_trophy_wenbills_nightmare, Has("Progressive Inventory Space", count=9) \
    & Has("Progressive Short Capacity", count=15) & can_play_wenbills_nightmare)

    event_gold_trophy_grob_olk = world.multiworld.get_location("Grob Olk Gold Trophy", world.player)
    world.set_rule(event_gold_trophy_grob_olk, Has("Progressive Inventory Space", count=9) \
    & Has("Progressive Short Capacity", count=15) & can_play_grob_olk)

def set_completion_condition(world: SWBTSAP, goal: int) -> None:
    world.set_completion_rule(_has_enough_trophies(world, goal))