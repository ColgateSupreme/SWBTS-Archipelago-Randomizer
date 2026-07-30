using HarmonyLib;

namespace SWBTS_AP.LocationPatches;

[HarmonyPatch(typeof(DayManager))]
[HarmonyPatch(nameof(DayManager.ChoosePlanet))]
static class ChoosePlanetPatch
{
    static void Postfix(Planet planet)
    {
        string visitedPlanetLocation = $"Visit Planet: {planet.GetPlanetName()}";
        Plugin.CheckLocation(visitedPlanetLocation);
    }
}