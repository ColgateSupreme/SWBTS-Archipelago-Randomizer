# Space Warlord Baby Trading Simulator AP
This README is updated as of version __0.1.0__.

This is the repository for the archipelago multiworld randomizer mod for Space Warlord Baby Trading Simulator! Right now, this is in early alpha, and while the mod is playable, it is not stable. Below are details for setup and installation, how the mod works, and resources to ask questions and report bugs.

## Installation Instructions

- Download SWBTSvX.X.X.zip and sw_baby_trading_sim.apworld.
- Place sw_baby_trading_sim.apworld in the custom_worlds folder of your archipelago installation.
- Unzip the SWBTSvX.X.X.zip file into your game's root directory (where Space Warlord Baby Trading Simulator.exe can be found).
- Launch the game through Steam, connect, and play!

## Mod Explanation
As mentioned, this is an archipelago randomizer implementation for Space Warlord Baby Trading Simulator. If you are unsure what that means, check out [archipelago.gg](https://archipelago.gg "Archipelago")! The general playthrough is fairly straightforward.
### Randomized Items
Core campaign characters are always randomized, as well as stock inventory slots and short capacity slots. 

Depending on settings, you can also randomize planet access and consultant access, requiring them to be unlocked through the multiworld before use. This is the intended way to play, but they can be disabled for an easier time.

Fillers include simple credit boosts, useless items, traps, and helpers. Traps can obscure your trading screen with static, cause it to rotate, or force you to buy/sell stocks without control. Helpers, at present, boost your starting credits for each character by a scalar multiple.
### Locations
Basic locations are sent by accumulating wealth (based on your current balance), trading large volumes in a single sale, earning daily profit thresholds, and surviving days with each character.

Depending on settings, locations may also be sent for visiting new planets for the first time, trading on new baby species, hiring consultants, or even encountering random life events.

__NOTE:__ At present, there is _no logic in place_ for life event randomization! With over 1,000 checks, this is likely to cause unsolvable, or at the least incredibly painful, seeds. Only use if you're seeking pain.

### [WIP Features and known issues]
Some features are either partially implemented or still in testing. Below are summaries for each.
- EventSanity: Randomizes life events. As mentioned, the logic for this is a beast, and I am still working on datamining how the event placements differ by planet, species, etc.
- Death Link: Death links can currently be sent but not received. This is a product of how the game handles event sequences. Interrupting days to trigger a death out of place can cause severe instability, and so the receipt is disabled until I can find an effective solution.
- Helpers/Traps: There are currently items labelled Bear Traps/Bull Helpers. These are intended to cause the stock market to plummet or surge when received, but seem to be highly inconsistent in how or whether they work. They likewise have had functions temporarily removed until a solution is identified.

## Problems?
If you encounter bugs while playing through, I want to hear about them! Please open an issue here on github as they arise. My ability to test and troubleshoot is limited, so the more hands, the better :) Thank you for your help!
