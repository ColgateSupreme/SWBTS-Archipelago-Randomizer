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
            if (GameManager.instance?.gameSceneManager?.GetStateManager()?.GetTradingState() != null)
            {
                UITradingDayInterferenceManager interferenceManager = GameManager.instance.gameSceneManager
                    .GetStateManager().GetTradingState().GetInterferenceManager();
                interferenceManager.GetHealthIndicatorInterference().ObscureForNumberOfTicks(30);
                interferenceManager.GetMainGraphInterference().ObscureForNumberOfTicks(30);
            }
            else
            {
                TrapQueue.Enqueue(item);
            }
        }
        else if (item == "Gravity Trap")
        {
            if (GameManager.instance?.gameSceneManager?.GetStateManager()?.GetTradingState() != null)
            {
                GameManager.instance.StartCoroutine(FlipTrapCoroutine());
            }
            else
            {
                TrapQueue.Enqueue(item);
            }
        }
        else if (item == "Panic Sale Trap")
        {
            if (GameManager.instance?.gameSceneManager?.GetStateManager()?.GetTradingState() != null)
            {
                GameManager.instance.StartCoroutine(CashStockNextFrame());
            }
            else
            {
                TrapQueue.Enqueue(item);
            }
        }
        else if (item == "Short Trap")
        {
            if (GameManager.instance?.gameSceneManager?.GetStateManager()?.GetTradingState() != null)
            {
                GameManager.instance.StartCoroutine(ShortStockNextFrame());
            }
            else
            {
                TrapQueue.Enqueue(item);
            }
        }
        else if (item == "Bear Trap")
        {
            if (GameManager.instance?.gameSceneManager?.GetStateManager()?.GetTradingState() != null)
            {
                BearMarketTrapEffect();
            }
            else
            {
                TrapQueue.Enqueue(item);
            }
        }
    }

    private static readonly Queue<string> TrapQueue = new();
    
    private static IEnumerator FlipTrapCoroutine()
    {
        bool? flipped = Traverse.Create(typeof(UITradingDayGaugeLine)).Field("flipped").GetValue() as bool?;
        if (flipped != true)
        {
            GameManager.instance.gameSceneManager.GetStateManager().GetTradingState().FlipGraph(true);
            yield return (object) new WaitForSeconds(10);
            GameManager.instance.gameSceneManager.GetStateManager().GetTradingState().FlipGraph(false);
        }
    }

    private static IEnumerator CashStockNextFrame()
    {
        yield return null;
        GameManager.instance.gameSceneManager.GetStateManager().GetTradingState().TryToCashStock();
    }

    private static IEnumerator ShortStockNextFrame()
    {
        yield return null;
        GameManager.instance.gameSceneManager.GetStateManager().GetTradingState().BeginShorting();
    }

    private static void BearMarketTrapEffect()
    {
        /*
        GameSceneManager gameSceneManager = GameManager.instance.gameSceneManager;
        Baby baby = gameSceneManager.GetDayManager().GetTargetedDailyBaby(); //GetStateManager().GetTradingState().CurrentBaby();
        int currentTick = gameSceneManager.GetStateManager().GetTradingState().GetCurrentTick();
        long currentPrice = gameSceneManager.GetStateManager().GetTradingState().GetCurrentStockPrice();
        long valueChange = (long)(currentPrice * 0.6 - currentPrice);
        foreach (Baby.TickInformation tick in baby.ticks)
        {
            if (tick.index > currentTick)
                tick.rawValue = Math.Max(tick.rawValue + valueChange, 15000); // Crash by 40%
        }
        baby.SetStockValueStats();
        */
    }

    [HarmonyPatch(typeof(GSTradingDay), "IntroComplete")]
    public static class GSTradingDay_IntroCompletePatch
    {
        private static void Postfix()
        {
            while (TrapQueue.Count > 0)
            {
                string item = TrapQueue.Dequeue();
                GiveItem(item);
            }
        }
    }
}