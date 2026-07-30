using HarmonyLib;

namespace SWBTS_AP.LocationPatches;

[HarmonyPatch(typeof(MetaProgressManager))]
[HarmonyPatch(nameof(MetaProgressManager.MarkSpeciesTraded))]
static class MarkSpeciesTradedPatch
{
    static void Postfix(Species species)
    { 
        string tradedSpeciesLocation = $"Trade Species: {species.speciesName}";
        Plugin.CheckLocation(tradedSpeciesLocation);
    }
}