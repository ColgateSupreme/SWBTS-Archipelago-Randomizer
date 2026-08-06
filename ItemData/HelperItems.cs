using HarmonyLib;

namespace SWBTS_AP.ItemData;

public class HelperItems
{
    private static int creditHelperTotal = 0;
    public static void GiveItem(string item)
    {
        if (item == "Credit Helper")
        {
            creditHelperTotal ++; // Applies only on starting a new campaign
        }
        else if (item == "Bull Helper")
        {
            BullMarketHelperEffect();
        }
    }

    private static void BullMarketHelperEffect()
    {
        /*
        GameSceneManager gameSceneManager = GameManager.instance.gameSceneManager;
        Baby baby = gameSceneManager.GetDayManager().GetTargetedDailyBaby();
        int currentTick = gameSceneManager.GetStateManager().GetTradingState().GetCurrentTick();
        long currentPrice = gameSceneManager.GetStateManager().GetTradingState().GetCurrentStockPrice();
        long valueChange = (long)(currentPrice * 1.4 - currentPrice);
        foreach (Baby.TickInformation tick in baby.ticks)
        {
            if (tick.index > currentTick)
                tick.rawValue = tick.rawValue + valueChange; // Increase market value by 40%
        }
        baby.SetStockValueStats();
        */
    }

    [HarmonyPatch(typeof(CampaignBlueprint), "GetStartingFunds")]
    public class GetStartingFundsPatch
    {
        static void Postfix(ref long __result)
        {
            double totalCreditMultiplier = ((0.1 * creditHelperTotal) + 1);
            __result = (long)(__result * totalCreditMultiplier);
        }
    }
}