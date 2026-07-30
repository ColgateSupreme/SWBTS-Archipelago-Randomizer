using System.Linq;
using HarmonyLib;

namespace SWBTS_AP.ItemData;

public class PlanetItems
{
    private static readonly HashSet<string> UnlockedPlanets = new()
    {
        "AOR286-4"
    };
    
    public static void GiveItem(string item)
    {
        string name = item.Substring("Unlock Planet: ".Length);
        UnlockedPlanets.Add(name);
    }
    
    // Move this eventually into its own patches file:
    [HarmonyPatch(typeof(CampaignState), "GetAvailablePlanets")]
    public class GetAvailablePlanetsPatch
    {
        public static void Postfix(ref Planet[] __result)
        {
            __result = __result.Where(planet =>
            {
                string planetName = planet.GetPlanetName();
                return UnlockedPlanets.Contains(planetName);
            }).ToArray();
        }
    }
}