using HarmonyLib;
using SWBTS_AP.LocationData;

namespace SWBTS_AP.LocationPatches;

[HarmonyPatch(typeof(GSTradingDay))]
[HarmonyPatch(nameof(GSTradingDay.TryToCashStock))]
static class TryToCashStockPatch
{
    static void Prefix(GSTradingDay __instance, out int __state)
    {
        __state = Traverse.Create(__instance)
            .Field("statTotalCashes")
            .GetValue<int>();
    }
    static void Postfix(GSTradingDay __instance, int __state)
    {
        int currentCashes = Traverse.Create(__instance)
            .Field("statTotalCashes")
            .GetValue<int>();
        if (currentCashes == __state)
            return;

        // If we make it here, stock was actually sold
        long salePrice = __instance.GetCurrentStockPrice();
        long averageBuyPrice = __instance.GetAverageStockInvestment();
        long profit = salePrice - averageBuyPrice;
        // Then use these to calculate checks
        foreach (long gain in TradeLocations.TradeProfitMilestones)
            if (profit >= gain)
                Plugin.CheckLocation($"Trade Profit: Earn {gain} Credits");
        foreach (long loss in TradeLocations.TradeLossMilestones)
            if (profit <= loss)
                Plugin.CheckLocation($"Trade Loss: Lose {Math.Abs(loss)} Credits");
    }
}