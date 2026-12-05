using HarmonyLib;

namespace SWBTS_AP;

public class ScenarioHandler
{
    
}

[HarmonyPatch(typeof(ScenarioManager))]
[HarmonyPatch(nameof(ScenarioManager.GetAvailableScenarios))]
static class GetAvailableScenariosPatch
{
    static void Postfix(ref CampaignBlueprint[] __result)
    {
        __result = null;
    }
}