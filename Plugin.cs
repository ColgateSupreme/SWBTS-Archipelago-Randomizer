using BepInEx;
using BepInEx.Logging;
using BepInEx.Unity.Mono;
using HarmonyLib;

namespace SWBTSArchipelagoRandomizer;

[BepInPlugin("colgatesupreme.SWBTS.archipelago", "SWBTS Archipelago Randomizer", "0.0.1")]
public class Plugin : BaseUnityPlugin
{
    internal static new ManualLogSource Logger;

    private void Awake()
    {
        // Plugin startup logic
        Logger = base.Logger;
        var harmony = new Harmony("colgatesupreme.SWBTS.archipelago");
        harmony.PatchAll();
        Logger.LogInfo("SWBTS Archipelago Randomizer is loaded!");
    }
}

// Log each time the day ends so we know we can patch here
[HarmonyPatch(typeof(CampaignState))]
[HarmonyPatch(nameof(CampaignState.AdvanceDay))]
static class AdvanceDayPatch
{
    static void Prefix(CampaignState __instance)
    {
        Plugin.Logger.LogInfo($"Day Ended: {__instance.GetCurrentDay()}");
    }
}

// Log each time a life event is received so we know we can patch here
[HarmonyPatch(typeof(MetaProgressManager))]
[HarmonyPatch(nameof(MetaProgressManager.MarkLifeEventAsViewed))]
static class MarkLifeEventAsViewedPatch
{
    static void Postfix(LifeEvent lifeEvent)
    {
        Plugin.Logger.LogInfo($"Event object:{lifeEvent.name}");
        Plugin.Logger.LogInfo($"Event Localized term:{lifeEvent.eventText.mTerm}");
        Plugin.Logger.LogInfo($"Event Localized display:{lifeEvent.eventText}");
    }
}

// Log each time a species is traded so we know we can patch here
[HarmonyPatch(typeof(MetaProgressManager))]
[HarmonyPatch(nameof(MetaProgressManager.MarkSpeciesTraded))]
static class MarkSpeciesTradedPatch
{
    static void Postfix(Species species)
    {
        Plugin.Logger.LogInfo($"Species object: {species.name}");
        Plugin.Logger.LogInfo($"Species Localized term: {species.speciesName.mTerm}");
        Plugin.Logger.LogInfo($"Species Localized display: {species.speciesName}");
    }
}

// Log each time a planet is visited so we know we can patch here
[HarmonyPatch(typeof(DayManager))]
[HarmonyPatch(nameof(DayManager.ChoosePlanet))]
static class ChoosePlanetPatch
{
    static void Postfix(Planet planet)
    {
        Plugin.Logger.LogInfo($"Planet object: {planet}");
        Plugin.Logger.LogInfo($"Planet name: {planet.name}");
    }
}

// Log each time a consultant is visited so we know we can patch here
[HarmonyPatch(typeof(GSPreTrading))]
[HarmonyPatch(nameof(GSPreTrading.ChooseConsultant))]
static class ChooseConsultantPatch
{
    static void Postfix(Consultant consultant)
    {
        Plugin.Logger.LogInfo($"Consultant object: {consultant}");
        Plugin.Logger.LogInfo($"Consultant name: {consultant.name}");
    }
}
