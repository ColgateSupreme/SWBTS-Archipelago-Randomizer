using System.Linq;
using HarmonyLib;
using SWBTS_AP.LocationData;

namespace SWBTS_AP.ItemData;

public class CampaignItems
{
    private static readonly HashSet<string> UnlockedCampaigns = new()
    {
        "DEMO CAMPAIGN 1"
    };
    
    private static string GetCampaignID(string displayName)
    {
        return CampaignLocations.Campaigns.FirstOrDefault(x => x.Value.DisplayName == displayName).Key;
    }
    public static void GiveItem(string item)
    {
        // Pull the character name from the item text
        string name = item.Substring("Unlock Campaign: ".Length);
        // Check its campaign ID from the CampaignLocations table
        // Add that ID to the unlock list
        UnlockedCampaigns.Add(GetCampaignID(name));
    }
    // Move this eventually into its own patches file:
    [HarmonyPatch(typeof(CampaignManager), "GetAvailableStoryCampaigns")]
    public class GetAvailableStoryCampaignsPatch
    {
        static void Postfix(ref CampaignBlueprint[] __result)
        {
            __result = __result.Where(blueprint =>
                {
                    string campaignId = GameManager.instance.GetObjectDatabase()
                        .GetReferenceFromCampaignBlueprint(blueprint);
                    return CampaignItems.UnlockedCampaigns.Contains(campaignId);
                })
                .ToArray();
        }
    }

    // Make sure that the unlocked campaigns are registered as unlocked in-game
    // Technically, this is sufficient over the GetAvailableStoryCampaigns patch,
    // but the UI effect of having them completely absent is nice
    [HarmonyPatch(typeof(CampaignBlueprint), "IsCampaignUnlocked")]
    public class IsCampaignUnlockedPatch
    {
        static void Postfix(CampaignBlueprint __instance, ref bool __result)
        {
            string campaignId = GameManager.instance.GetObjectDatabase()
                .GetReferenceFromCampaignBlueprint(__instance);
            __result = CampaignItems.UnlockedCampaigns.Contains(campaignId);
        }
    }
}