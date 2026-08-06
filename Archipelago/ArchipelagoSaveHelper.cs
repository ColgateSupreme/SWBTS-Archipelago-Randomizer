using HarmonyLib;
using Newtonsoft.Json;
using SWBTS_AP.ItemData;
using UnityEngine;

namespace SWBTS_AP;

public class ArchipelagoSaveHelper : MonoBehaviour
{
    private static ArchipelagoData ServerData;
    private const string AP_SAVESTATE_FILE_NAME = "SWBTS_AP_Save";
    public static bool LoadingSave;

    class APSaveData
    {
        public int LastCheckedItemIndex = -1;
        public List<string> CheckedLocations = new();
        public List<string> CheckedGoalLocations = new();
        public List<string> UnlockedCampaigns = new(){"DEMO CAMPAIGN 1"};
        public List<string> UnlockedConsultants = new();
        public List<string> UnlockedPlanets = new(){"AOR286-4"};
        public int totalStockInventory = 1;
        public int totalShortInventory = 1;
    }
    
    [HarmonyPatch(typeof(SaveSystem), "SaveAllData")]
    private static class SaveAPData_Patch
    {
        private static void Postfix()
        {
            SaveData(ArchipelagoClient.seed);
        }
    }
    
    private static void SaveData(string saveSlot)
    {
        string saveFilePath = Path.Combine(Application.persistentDataPath, $"{AP_SAVESTATE_FILE_NAME}_{saveSlot}.sav");
        Plugin.Logger.LogInfo($"CheckedLocations null: {Plugin.CheckedLocations == null}");
        Plugin.Logger.LogInfo($"CheckedGoalLocations null: {Plugin.CheckedGoalLocations == null}");
        Plugin.Logger.LogInfo($"UnlockedCampaigns null: {CampaignItems.UnlockedCampaigns == null}");
        Plugin.Logger.LogInfo($"UnlockedConsultants null: {ConsultantItems.UnlockedConsultants == null}");
        Plugin.Logger.LogInfo($"UnlockedPlanets null: {PlanetItems.UnlockedPlanets == null}");
        var data = new APSaveData
        {
            LastCheckedItemIndex = Plugin.LastCheckedItemIndex,
            CheckedLocations = Plugin.CheckedLocations.ToList(),
            CheckedGoalLocations = Plugin.CheckedGoalLocations.ToList(),
            UnlockedCampaigns = CampaignItems.UnlockedCampaigns.ToList(),
            UnlockedConsultants = ConsultantItems.UnlockedConsultants.ToList(),
            UnlockedPlanets = PlanetItems.UnlockedPlanets.ToList(),
            totalStockInventory = InventoryItems.totalStockInventory,
            totalShortInventory = InventoryItems.totalShortInventory,
        };
        
        string saveData = JsonConvert.SerializeObject(data, Formatting.Indented);
        File.WriteAllText(saveFilePath, saveData);
        Plugin.Logger.LogInfo("Archipelago save data written to: " + saveFilePath);
    }
    
    public static void ReadSaveData(string seed)
    {
        LoadingSave = true;
        
        Plugin.Logger.LogInfo("READING SAVE FOR SEED" + seed);
        var saveData = GrabSaveDataForSlot(seed);
        Plugin.Logger.LogInfo("SAVE SLOT DATA RETRIEVED");

        Plugin.LastCheckedItemIndex = saveData.LastCheckedItemIndex;
        Plugin.CheckedLocations = new HashSet<string>(saveData.CheckedLocations);
        Plugin.CheckedGoalLocations = new HashSet<string>(saveData.CheckedGoalLocations);
        CampaignItems.UnlockedCampaigns =  new HashSet<string>(saveData.UnlockedCampaigns);
        ConsultantItems.UnlockedConsultants = new HashSet<string>(saveData.UnlockedConsultants);
        PlanetItems.UnlockedPlanets = new HashSet<string>(saveData.UnlockedPlanets);
        InventoryItems.totalStockInventory = saveData.totalStockInventory;
        InventoryItems.totalShortInventory = saveData.totalShortInventory;
        
        Plugin.Logger.LogInfo($"Loaded AP Save: {Plugin.LastCheckedItemIndex} items and {Plugin.CheckedLocations.Count} locations read.");
        Plugin.Logger.LogInfo($"Number of goal events achieved: {Plugin.CheckedGoalLocations.Count}");

        ArchipelagoClient.FinishLoading();
        LoadingSave = false;
    }

    private static APSaveData GrabSaveDataForSlot(string saveSlot)
    {
        string saveFilePath = Path.Combine(Application.persistentDataPath, $"{AP_SAVESTATE_FILE_NAME}_{saveSlot}.sav");
        if (!File.Exists(saveFilePath))
        {
            Plugin.Logger.LogError("No Archipelago save data found!");
            Plugin.Logger.LogError("Initializing a new save...");
            return new APSaveData();
        }
        try
        {
            Plugin.Logger.LogInfo($"Loading Save With Seed {saveSlot}...");
            return JsonConvert.DeserializeObject<APSaveData>(File.ReadAllText(saveFilePath)) ?? new APSaveData();
        }
        catch (Exception e)
        {
            Plugin.Logger.LogError($"Archipelago save data couldn't be read: {e}");
            Plugin.Logger.LogError("Initializing a new save...");
            return new APSaveData();
        }
    }
}