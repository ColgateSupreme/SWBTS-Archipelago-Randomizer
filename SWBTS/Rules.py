from __future__ import annotations

from typing import TYPE_CHECKING

from rule_builder.options import OptionFilter
from rule_builder.rules import Has, HasAll, Rule

from .Options import NumberOfGoldTrophiesRequired
from .Items import event_item_table

if TYPE_CHECKING:
    from .World import SWBTSAP

def _has_enough_trophies(world: SWBTSAP, goal: int):
    count = sum(state.has(event_item, world.player) for event_item in event_item_table)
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

    # Campaign Access Logic
    # Needs the player to have any one of the planets that can access that campaign (so they can actually start a day)
    can_play_mr_zip_it = (
        can_access_gooble_gibby
        | can_access_sequa_lux
    )
    can_play_wenbill = (
        can_access_cantor_vantis
        | can_access_monto_classica_mxv
        | can_access_rimos_7
        | can_access_sequa_lux
    )
    can_play_holmit_miskie = (
        can_access_cantor_vantis
        | can_access_gooble_gibby
        | can_access_infernus_axion
        | can_access_monto_classica_mxv
        | can_access_rimos_7
    )
    can_play_nuria_voll = (
        can_access_gooble_gibby
        | can_access_monto_classica_mxv
        | can_access_sequa_lux
    )
    can_play_rep_hoddle = (
        can_access_cantor_vantis
        | can_access_gooble_gibby
        | can_access_infernus_axion
        | can_access_sequa_lux
    )
    can_play_bho_maximum = (
        can_access_cantor_vantis
        | can_access_gooble_gibby
        | can_access_infernus_axion
        | can_access_monto_classica_mxv
        | can_access_sequa_lux
    )
    can_play_fulds = (
        can_access_cantor_vantis
        | can_access_gooble_gibby
        | can_access_infernus_axion
        | can_access_monto_classica_mxv
        | can_access_sequa_lux
    )
    can_play_avett_clime = (
        can_access_cantor_vantis
        | can_access_gooble_gibby
        | can_access_infernus_axion
        | can_access_monto_classica_mxv
        | can_access_rimos_7
        | can_access_sequa_lux
    )
    can_play_citizen_grumble = (
        can_access_gooble_gibby
        | can_access_monto_classica_mxv
        | can_access_rimos_7
        | can_access_sequa_lux
    )
    can_play_wengrave_shup = (
        can_access_cantor_vantis
        | can_access_gooble_gibby
        | can_access_infernus_axion
        | can_access_monto_classica_mxv
        | can_access_rimos_7
        | can_access_sequa_lux
    )
    can_play_xx_terror23_xx = (
        can_access_cantor_vantis
        | can_access_infernus_axion
        | can_access_monto_classica_mxv
        | can_access_rimos_7
    )
    can_play_wenbills_nightmare = (
        can_access_cantor_vantis
        | can_access_infernus_axion
        | can_access_monto_classica_mxv
        | can_access_rimos_7
        | can_access_sequa_lux
    )
    can_play_grob_olk = (
        can_access_cantor_vantis
        | can_access_gooble_gibby
        | can_access_monto_classica_mxv
        | can_access_rimos_7
        | can_access_sequa_lux
    )

    # Consultant unlock logic
    # Needs the player to have the consultant and any of the characters that can hire them

    can_access_arbiter_filigree = (
        Has("Unlock Consultant: Arbiter Filigree")
        & (
            (Has("Unlock Campaign: Mr. Zip It") & can_play_mr_zip_it)
            | (Has("Unlock Campaign: B'ho Maximum") & can_play_bho_maximum)
            | (Has("Unlock Campaign: Citizen Grumble") & can_play_citizen_grumble)
            | (Has("Unlock Campaign: Wenbill's Nightmare") & can_play_wenbills_nightmare)
        )
    )
    can_access_chad_shakespeare = (
        Has("Unlock Consultant: Chad Shakespeare")
        & (
            (Has("Unlock Campaign: Mr. Zip It") & can_play_mr_zip_it)
            | (Has("Unlock Campaign: Nuria Voll") & can_play_nuria_voll)
            | (Has("Unlock Campaign: Rep. Hoddle") & can_play_rep_hoddle)
            | (Has("Unlock Campaign: Wengrave Shup") & can_play_wengrave_shup)
        )
    )
    can_access_confused_jampus = (
        Has("Unlock Consultant: Confused Jampus")
    )
    can_access_economic_assessor_lorton = (
        Has("Unlock Consultant: Economic Assessor Lorton")
        & (
            (Has("Unlock Campaign: Rep. Hoddle") & can_play_rep_hoddle)
            | (Has("Unlock Campaign: B'ho Maximum") & can_play_bho_maximum)
        )
    )
    can_access_ex_cultist_nilla = (
        Has("Unlock Consultant: Ex-Cultist Nilla")
        & (
            (Has("Unlock Campaign: B'ho Maximum") & can_play_bho_maximum)
            | (Has("Unlock Campaign: Wenbill's Nightmare") & can_play_wenbills_nightmare)
        )
    )
    can_access_farmer_popkin = (
        Has("Unlock Consultant: Farmer Popkin")
    )
    can_access_representative_bobbo = (
        Has("Unlock Consultant: Representative Bobbo")
        & (
            (Has("Unlock Campaign: Holmit Miskie") & can_play_holmit_miskie)
            | (Has("Unlock Campaign: Nuria Voll") & can_play_nuria_voll)
            | (Has("Unlock Campaign: B'ho Maximum") & can_play_bho_maximum)
            | (Has("Unlock Campaign: xX_Terror23_Xx") & can_play_xx_terror23_xx)
        )
    )
    can_access_soup_starstream = (
        Has("Unlock Consultant: Soup Starstream")
        & (
            (Has("Unlock Campaign: Mr. Zip It") & can_play_mr_zip_it)
            | (Has("Unlock Campaign: Rep. Hoddle") & can_play_rep_hoddle)
            | (Has("Unlock Campaign: Avett Clime") & can_play_avett_clime)
            | (Has("Unlock Campaign: Wenbill's Nightmare") & can_play_wenbills_nightmare)
        )
    )
    can_access_swarm_baby_love_forever = (
        Has("Unlock Consultant: SWARM BABY LOVE FOREVER")
        & (
            (Has("Unlock Campaign: Wenbill") & can_play_wenbill)
            | (Has("Unlock Campaign: Holmit Miskie") & can_play_holmit_miskie)
            | (Has("Unlock Campaign: Nuria Voll") & can_play_nuria_voll)
            | (Has("Unlock Campaign: Fulds") & can_play_fulds)
            | (Has("Unlock Campaign: Wengrave Shup") & can_play_wengrave_shup)
            | (Has("Unlock Campaign: Wenbill's Nightmare") & can_play_wenbills_nightmare)
        )
    )
    can_access_thought_leader_yugon = (
        Has("Unlock Consultant: Thought Leader Yugon")
        & (
            (Has("Unlock Campaign: Nuria Voll") & can_play_nuria_voll)
            | (Has("Unlock Campaign: Rep. Hoddle") & can_play_rep_hoddle)
            | (Has("Unlock Campaign: Fulds") & can_play_fulds)
            | (Has("Unlock Campaign: Avett Clime") & can_play_avett_clime)
            | (Has("Unlock Campaign: Citizen Grumble") & can_play_citizen_grumble)
        )
    )
    can_access_weaver = (
        Has("Unlock Consultant: Weaver")
        & (
            (Has("Unlock Campaign: Holmit Miskie") & can_play_holmit_miskie)
            | (Has("Unlock Campaign: Rep. Hoddle") & can_play_rep_hoddle)
            | (Has("Unlock Campaign: Fulds") & can_play_fulds)
            | (Has("Unlock Campaign: Wengrave Shup") & can_play_wengrave_shup)
            | (Has("Unlock Campaign: Avett Clime") & can_play_avett_clime)
            | (Has("Unlock Campaign: Citizen Grumble") & can_play_citizen_grumble)
        )
    )
    can_access_woohoo_charlie = (
        Has("Unlock Consultant: Woohoo Charlie")
        & (
            (Has("Unlock Campaign: Mr. Zip It") & can_play_mr_zip_it)
            | (Has("Unlock Campaign: Wenbill") & can_play_wenbill)
            | (Has("Unlock Campaign: Grob Olk") & can_play_grob_olk)
            | (Has("Unlock Campaign: B'ho Maximum") & can_play_bho_maximum)
            | (Has("Unlock Campaign: Fulds") & can_play_fulds)
            | (Has("Unlock Campaign: Wenbill's Nightmare") & can_play_wenbills_nightmare)
            | (Has("Unlock Campaign: xX_Terror23_Xx") & can_play_xx_terror23_xx)
        )
    )

    # Species Access Logic
    # Requires access to the planets which house those species
    can_access_fuzzy_species = (can_access_gooble_gibby | can_access_monto_classica_mxv | can_access_rimos_7)
    can_access_insectoid_species = (can_access_monto_classica_mxv | can_access_aor286_4)
    can_access_robot_species = (can_access_rimos_7 | can_access_sequa_lux | can_access_cantor_vantis)
    can_access_gelatinous_species = (can_access_rimos_7 | can_access_sequa_lux | can_access_cantor_vantis)
    can_access_monster_species = (can_access_monto_classica_mxv)
    can_access_rock_species = (can_access_infernus_axion)
    can_access_pancake_species = (can_access_rimos_7 | can_access_sequa_lux | can_access_cantor_vantis)
    can_access_grey_species = (can_access_gooble_gibby | can_access_rimos_7 | can_access_cantor_vantis)
    can_access_plant_species = (can_access_monto_classica_mxv | can_access_aor286_4) 

    # APPLY LOGIC TO PLANETS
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
    world.set_rule(earn_10000_credits, lambda state: state.count("Progressive Inventory Space", world.player) >= 1)

    earn_100000_credits = world.get_location("Wealth: Earn 100000 Credits") #100,000 credits
    world.set_rule(earn_100000_credits, lambda state: (state.count("Progressive Inventory Space", world.player) >= 3) | (state.has("Unlock Campaign: Wengrave Shup", world.player) & can_play_wengrave_shup) \
    | (state.has("Unlock Campaign: xX_Terror23_Xx", world.player) & can_play_xx_terror23_xx))

    earn_1000000_credits = world.get_location("Wealth: Earn 1000000 Credits") #1,000,000 credits
    world.set_rule(earn_1000000_credits, lambda state: (state.count("Progressive Inventory Space", world.player) >= 5) | (state.has("Unlock Campaign: Wengrave Shup", world.player) & can_play_wengrave_shup) \
    | (state.has("Unlock Campaign: xX_Terror23_Xx", world.player) & can_play_xx_terror23_xx))

    earn_10000000_credits = world.get_location("Wealth: Earn 10000000 Credits") #10,000,000 credits
    world.set_rule(earn_10000000_credits, lambda state: (state.count("Progressive Inventory Space", world.player) >= 7) | (state.has("Unlock Campaign: xX_Terror23_Xx", world.player) & can_play_xx_terror23_xx))

    earn_100000000_credits = world.get_location("Wealth: Earn 100000000 Credits") #100,000,000 credits
    world.set_rule(earn_100000000_credits, lambda state: (state.count("Progressive Inventory Space", world.player) >= 9) and ((state.has("Unlock Campaign: Wengrave Shup", world.player) & can_play_wengrave_shup) \
    | (state.has("Unlock Campaign: xX_Terror23_Xx", world.player) & can_play_xx_terror23_xx)))

    earn_1000000000_credits = world.get_location("Wealth: Earn 1000000000 Credits") #1,000,000,000 credits
    world.set_rule(earn_1000000000_credits, lambda state: (state.count("Progressive Inventory Space", world.player) >= 9) and ((state.has("Unlock Campaign: Wengrave Shup", world.player) & can_play_wengrave_shup) \
    | (state.has("Unlock Campaign: xX_Terror23_Xx", world.player) & can_play_xx_terror23_xx)))

    profit_1000_credits = world.get_location("Trade Profit: Earn 1000 Credits") #1,000 credits
    world.set_rule(profit_1000_credits, lambda state: state.count("Progressive Inventory Space", world.player) >= 2)

    lose_1000_credits = world.get_location("Trade Loss: Lose 1000 Credits") #1,000 credits
    world.set_rule(lose_1000_credits, lambda state: state.count("Progressive Inventory Space", world.player) >= 2)

    profit_10000_credits = world.get_location("Trade Profit: Earn 10000 Credits") #10,000 credits
    world.set_rule(profit_10000_credits, lambda state: (state.count("Progressive Inventory Space", world.player) >= 5) | (state.has("Unlock Campaign: Rep. Hoddle", world.player) & can_play_rep_hoddle) \
    | (state.has("Unlock Campaign: Wengrave Shup", world.player) & can_play_wengrave_shup) | (state.has("Unlock Campaign: xX_Terror23_Xx", world.player) & can_play_xx_terror23_xx))

    lose_10000_credits = world.get_location("Trade Loss: Lose 10000 Credits") #10,000 credits
    world.set_rule(lose_10000_credits, lambda state: (state.count("Progressive Inventory Space", world.player) >= 5) | (state.has("Unlock Campaign: Wengrave Shup", world.player) & can_play_wengrave_shup) \
    | (state.has("Unlock Campaign: xX_Terror23_Xx", world.player) & can_play_xx_terror23_xx))

    profit_100000_credits = world.get_location("Trade Profit: Earn 100000 Credits") #100,000 credits
    world.set_rule(profit_100000_credits, lambda state: (state.count("Progressive Inventory Space", world.player) >= 9) | (state.has("Unlock Campaign: Wengrave Shup", world.player) & can_play_wengrave_shup) \
    | (state.has("Unlock Campaign: xX_Terror23_Xx", world.player) & can_play_xx_terror23_xx))

    lose_100000_credits = world.get_location("Trade Loss: Lose 100000 Credits") #100,000 credits
    world.set_rule(lose_100000_credits, lambda state: (state.count("Progressive Inventory Space", world.player) >= 9) | (state.has("Unlock Campaign: Wengrave Shup", world.player) & can_play_wengrave_shup) \
    | (state.has("Unlock Campaign: xX_Terror23_Xx", world.player) & can_play_xx_terror23_xx))

    
    # APPLY LOGIC TO SPECIES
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
    event_gold_trophy_pixem = world.get_location("Gold Trophy: Pixem")
    world.set_rule(event_gold_trophy_pixem, lambda state: state.count("Progressive Inventory Space", world.player) >= 1)

    event_gold_trophy_mr_zip_it = world.get_location("Gold Trophy: Mr. Zip It")
    world.set_rule(event_gold_trophy_mr_zip_it, lambda state: (state.has("Unlock Campaign: Mr. Zip It", world.player) and state.count("Progressive Inventory Space", world.player) >= 3 \
    and state.count("Progressive Short Capacity", world.player) >= 3 and can_play_mr_zip_it))

    event_gold_trophy_wenbill = world.get_location("Gold Trophy: Wenbill")
    world.set_rule(event_gold_trophy_wenbill, lambda state: (state.has("Unlock Campaign: Wenbill", world.player) and state.count("Progressive Inventory Space", world.player) >= 5 \
    and state.count("Progressive Short Capacity", world.player) >= 5 and can_play_wenbill))

    event_gold_trophy_holmit_miskie = world.get_location("Gold Trophy: Holmit Miskie")
    world.set_rule(event_gold_trophy_holmit_miskie, lambda state: (state.has("Unlock Campaign: Holmit Miskie", world.player) and state.count("Progressive Inventory Space", world.player) >= 1 \
    and state.count("Progressive Short Capacity", world.player) >= 3 and can_play_holmit_miskie))

    event_gold_trophy_nuria_voll = world.get_location("Gold Trophy: Nuria Voll")
    world.set_rule(event_gold_trophy_nuria_voll, lambda state: (state.has("Unlock Campaign: Nuria Voll", world.player) and state.count("Progressive Inventory Space", world.player) >= 1 \
    and state.count("Progressive Short Capacity", world.player) >= 5 and can_play_nuria_voll))

    event_gold_trophy_rep_hoddle = world.get_location("Gold Trophy: Rep. Hoddle")
    world.set_rule(event_gold_trophy_rep_hoddle, lambda state: (state.has("Unlock Campaign: Rep. Hoddle", world.player) and state.count("Progressive Inventory Space", world.player) >= 5 \
    and state.count("Progressive Short Capacity", world.player) >= 5 and can_play_rep_hoddle))

    event_gold_trophy_bho_maximum = world.get_location("Gold Trophy: B'ho Maximum")
    world.set_rule(event_gold_trophy_bho_maximum, lambda state: (state.has("Unlock Campaign: B'ho Maximum", world.player) and state.count("Progressive Inventory Space", world.player) >= 3 \
    and state.count("Progressive Short Capacity", world.player) >= 6 and can_play_bho_maximum))

    event_gold_trophy_fulds = world.get_location("Gold Trophy: Fulds")
    world.set_rule(event_gold_trophy_fulds, lambda state: (state.has("Unlock Campaign: Fulds", world.player) and state.count("Progressive Inventory Space", world.player) >= 3 \
    and state.count("Progressive Short Capacity", world.player) >= 5 and can_play_fulds))

    event_gold_trophy_avett_clime = world.get_location("Gold Trophy: Avett Clime")
    world.set_rule(event_gold_trophy_avett_clime, lambda state: (state.has("Unlock Campaign: Avett Clime", world.player) and state.count("Progressive Inventory Space", world.player) >= 5 \
    and state.count("Progressive Short Capacity", world.player) >= 8 and can_play_avett_clime))

    event_gold_trophy_citizen_grumble = world.get_location("Gold Trophy: Citizen Grumble")
    world.set_rule(event_gold_trophy_citizen_grumble, lambda state: (state.has("Unlock Campaign: Citizen Grumble", world.player) and state.count("Progressive Inventory Space", world.player) >= 5 \
    and state.count("Progressive Short Capacity", world.player) >= 5 and can_play_citizen_grumble))

    event_gold_trophy_wengrave_shup = world.get_location("Gold Trophy: Wengrave Shup")
    world.set_rule(event_gold_trophy_wengrave_shup, lambda state: (state.has("Unlock Campaign: Wengrave Shup", world.player) and state.count("Progressive Inventory Space", world.player) >= 9 \
    and state.count("Progressive Short Capacity", world.player) >= 15 and can_play_wengrave_shup))

    event_gold_trophy_xx_terror23_xx = world.get_location("Gold Trophy: xX_Terror23_Xx")
    world.set_rule(event_gold_trophy_xx_terror23_xx, lambda state: (state.has("Unlock Campaign: xX_Terror23_Xx", world.player) and state.count("Progressive Inventory Space", world.player) >= 6 \
    and state.count("Progressive Short Capacity", world.player) >= 15 and can_play_xx_terror23_xx))

    event_gold_trophy_wenbills_nightmare = world.get_location("Gold Trophy: Wenbill's Nightmare")
    world.set_rule(event_gold_trophy_wenbills_nightmare, lambda state: (state.has("Unlock Campaign: Wenbill's Nightmare", world.player) and state.count("Progressive Inventory Space", world.player) >= 9 \
    and state.count("Progressive Short Capacity", world.player) >= 15 and can_play_wenbills_nightmare))

    event_gold_trophy_grob_olk = world.get_location("Gold Trophy: Grob Olk")
    world.set_rule(event_gold_trophy_grob_olk, lambda state: (state.has("Unlock Campaign: Grob Olk", world.player) and state.count("Progressive Inventory Space", world.player) >= 9 \
    and state.count("Progressive Short Capacity", world.player) >= 15 and can_play_grob_olk))

def set_completion_condition(world: SWBTSAP, options: int) -> None:
    world.set_completion_rule(lambda state: _has_enough_trophies(world, options))