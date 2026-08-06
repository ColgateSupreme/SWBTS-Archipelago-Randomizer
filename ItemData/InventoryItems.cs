using HarmonyLib;
using UnityEngine;

namespace SWBTS_AP.ItemData;

public class InventoryItems
{
    public static int totalStockInventory = 1;
    public static int totalShortInventory = 1;

    public static void GiveItem(string item)
    {
        Plugin.Logger.LogInfo($"InventoryItems.GiveItem('{item}')");
        Plugin.Logger.LogInfo($"Inventory Space: {totalStockInventory}");
        Plugin.Logger.LogInfo($"Short Space: {totalShortInventory}");
        if (item == "Progressive Inventory Space")
            totalStockInventory++;
        if (item == "Progressive Short Capacity")
            totalShortInventory++;
        Plugin.Logger.LogInfo($"AFTER:");
        Plugin.Logger.LogInfo($"Inventory Space: {totalStockInventory}");
        Plugin.Logger.LogInfo($"Short Space: {totalShortInventory}");
    }
    
    [HarmonyPatch(typeof(CampaignState), "GetNumberOfColumnsPlayerCanBuy")]
    public static class StockBoxColumnPatch
    {
        public static bool Prefix(ref int __result)
        {
            __result = totalStockInventory;
            return false;
        }
    }

    [HarmonyPatch(typeof(CampaignState), "GetNumberOfStocksInAShort")]
    public static class ShortQuantityPatch
    {
        public static bool Prefix(ref int __result)
        {
            ActiveTilt[] retrievedTilts = new ActiveTilt[0];
            CampaignState campaign = GameManager.instance.campaignManager.GetActiveCampaign();
            if (!campaign.HasTilt(typeof (TiltShortValueMultiplier), out retrievedTilts))
            {
                __result = totalShortInventory;
                return false;
            }
            float num = 1f;
            foreach (ActiveTilt activeTilt in retrievedTilts)
                num *= (activeTilt.GetBlueprint() as TiltShortValueMultiplier).GetMultiplier();
            __result = Mathf.FloorToInt((float) totalShortInventory * num);
            return false;
        }
    }
}