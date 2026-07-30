using HarmonyLib;
using SWBTS_AP.LocationData;

namespace SWBTS_AP.LocationPatches;

[HarmonyPatch(typeof(GSTradingDay))]
[HarmonyPatch(nameof(GSTradingDay.EndState))]
static class EndStatePatch
{
    static void Postfix(GSTradingDay __instance)
    {
        long startingWealth = Traverse.Create(__instance)
            .Field("moneyAtTradingStart")
            .GetValue<long>();
        long endingWealth = GameManager.instance.campaignManager.GetActiveCampaign().GetMoney();
        long profit = GameManager.instance.gameSceneManager.GetDayManager().GetGrossTradingDay();
        if (profit > 0)
            Plugin.CheckLocation("Day Profit: First Profitable Day");
        if (endingWealth <= 0)
            Plugin.CheckLocation("Go Bankrupt");
        if (endingWealth >= startingWealth * 2)
            Plugin.CheckLocation("Day Profit: Double Your Wealth");
        if (endingWealth >= startingWealth * 3)
            Plugin.CheckLocation("Day Profit: Triple Your Wealth");
        if (endingWealth >= startingWealth * 5)
            Plugin.CheckLocation("Day Profit: Quintuple Your Wealth");
        foreach (long wealth in WealthLocations.WealthMilestones)
            if (endingWealth >= wealth)
                Plugin.CheckLocation($"Wealth: Earn {wealth} Credits");
    }
}