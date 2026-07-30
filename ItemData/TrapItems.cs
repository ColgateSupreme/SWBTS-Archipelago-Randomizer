using System.Collections;
using HarmonyLib;
using UnityEngine;

namespace SWBTS_AP.ItemData;

public class TrapItems: MonoBehaviour
{
    public static void GiveItem(string item)
    {
        if (item == "Static Trap")
        {
            UITradingDayInterferenceManager interferenceManager = GameManager.instance.gameSceneManager
                .GetStateManager().GetTradingState().GetInterferenceManager();
            interferenceManager.GetHealthIndicatorInterference().ObscureForNumberOfTicks(100);
            interferenceManager.GetMainGraphInterference().ObscureForNumberOfTicks(100);
        }
        else if (item == "Gravity Trap")
        {
            GameManager.instance.StartCoroutine(FlipTrapCoroutine());
        }
        else if (item == "Panic Sale Trap")
        {
            GameManager.instance.gameSceneManager.GetStateManager().GetTradingState().TryToCashStock();
        }
        else if (item == "Short Trap")
        {
            GameManager.instance.gameSceneManager.GetStateManager().GetTradingState().BeginShorting();
        }
        else if (item == "Bear Trap")
        {
            BearMarketTrapEffect();
        }
    }

    private static IEnumerator FlipTrapCoroutine()
    {
        bool? flipped = Traverse.Create(typeof(UITradingDayGaugeLine)).Field("flipped").GetValue() as bool?;
        if (flipped != true)
        {
            GameManager.instance.gameSceneManager.GetStateManager().GetTradingState().FlipGraph(true);
            yield return (object) new WaitForSeconds(5);
            GameManager.instance.gameSceneManager.GetStateManager().GetTradingState().FlipGraph(false);
        }
    }

    private static void BabyDamageTrapEffect()
    {
       // public override void Modify(BabyGenerator.GenerationData data)
        //{
        //    data.health -= 10;
        //}
    }

    private static void BearMarketTrapEffect()
    {
        GameSceneManager gameSceneManager = GameManager.instance.gameSceneManager;
        Baby baby = gameSceneManager.GetDayManager().GetTargetedDailyBaby();
        int currentTick = gameSceneManager.GetStateManager().GetTradingState().GetCurrentTick();
        long currentPrice = gameSceneManager.GetStateManager().GetTradingState().GetCurrentStockPrice();
        long valueChange = (long)(currentPrice * 0.6 - currentPrice);
        foreach (Baby.TickInformation tick in baby.ticks)
        {
            if (tick.index > currentTick)
                tick.rawValue = Math.Max(tick.rawValue + valueChange, 15000); // Crash by 40%
        }
        baby.SetStockValueStats();
    }
}