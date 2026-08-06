using BandoWare.GameplayTags;
using HarmonyLib;
using SWBTS_AP.LocationData;

namespace SWBTS_AP.LocationPatches;

// Send locations when each day is completed
[HarmonyPatch(typeof(CampaignState))]
[HarmonyPatch(nameof(CampaignState.AdvanceDay))]
static class AdvanceDayPatch
{
    static void Prefix(CampaignState __instance)
    {
        int dayEnded = __instance.GetCurrentDay(); // Number of Day just ended
        CampaignBlueprint blueprint = __instance.GetBlueprint();
        string campaignId = GameManager.instance.GetObjectDatabase().GetReferenceFromCampaignBlueprint(blueprint);
        if (!CampaignLocations.Campaigns.TryGetValue(campaignId, out CampaignLocationData campaignData))
            return;
        string currentCharacterName = campaignData.DisplayName;
        
        string dayEndLocation = $"Complete Day {dayEnded} ({currentCharacterName})";
        if (dayEnded > 0)
            Plugin.CheckLocation(dayEndLocation);
    }
}

// Send locations when campaigns are completed
[HarmonyPatch(typeof(CampaignState))]
[HarmonyPatch(nameof(CampaignState.CreateCompletionState))]
static class CreateCompletionStatePatch
{
    static void Postfix(CampaignState __instance)
    {
        CampaignBlueprint blueprint = __instance.GetBlueprint();
        string campaignId = GameManager.instance.GetObjectDatabase().GetReferenceFromCampaignBlueprint(blueprint);
        if (!CampaignLocations.Campaigns.TryGetValue(campaignId, out CampaignLocationData campaignData))
            return;
        string currentCharacterName = campaignData.DisplayName;
        if (__instance.GetCompletionState() == CampaignState.CompletionState.Complete)
        {
            Plugin.CheckLocation($"Win Campaign ({currentCharacterName})");
            CampaignBlueprint.GoalTier goalTier = __instance.GetCurrentGoalRating();
            switch (goalTier)
            {
                case CampaignBlueprint.GoalTier.Gold:
                    Plugin.CheckLocation($"Bronze Trophy ({currentCharacterName})");
                    Plugin.CheckLocation($"Silver Trophy ({currentCharacterName})");
                    Plugin.CheckLocation($"Gold Trophy ({currentCharacterName})");
                    Plugin.CheckedGoalLocations.Add($"Gold Trophy ({currentCharacterName})");
                    Plugin.CheckGoalStatus();
                    break;
                case CampaignBlueprint.GoalTier.Silver:
                    Plugin.CheckLocation($"Bronze Trophy ({currentCharacterName})");
                    Plugin.CheckLocation($"Silver Trophy ({currentCharacterName})");
                    break;
                case CampaignBlueprint.GoalTier.Bronze:
                    Plugin.CheckLocation($"Bronze Trophy ({currentCharacterName})");
                    break;
            }
        }
        GameManager.instance.saveSystem.SaveAllData(); // The game is dumb and saves before this method finishes but after creating the completion state, so we have to save again
    }
}
