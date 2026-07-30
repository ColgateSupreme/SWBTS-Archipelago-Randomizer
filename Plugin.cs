using BepInEx;
using BepInEx.Logging;
using System;
using System.Collections;
using System.Collections.Generic;
using System.Globalization;
using HarmonyLib;
using Archipelago.MultiClient.Net;
using SWBTS_AP.LocationData;
using UnityEngine;
using UnityEngine.SceneManagement;

namespace SWBTS_AP;

[BepInPlugin(PluginGUID, PluginName, PluginVersion)]
public class Plugin : BaseUnityPlugin
{
    public const string PluginGUID = "colgatesupreme.SWBTS.archipelago";
    public const string PluginName = "SWBTS Archipelago Randomizer";
    public const string PluginVersion = "0.0.1";
    
    public const string ModDisplayInfo = $"{PluginName} v{PluginVersion}";
    private const string APDisplayInfo = $"Archipelago v0.6.7";
    internal new static ManualLogSource Logger;
    public static ArchipelagoClient ArchipelagoClient;
    internal static HashSet<string> CheckedLocations = new();

    private void Awake()
    {
        // Plugin startup logic
        Logger = base.Logger;
        var harmony = new Harmony(PluginGUID);
        Logger.LogInfo("Applying Harmony patches...");
        harmony.PatchAll();
        Logger.LogInfo("Harmony patches applied.");
        Logger.LogInfo("SWBTS Archipelago Randomizer is loaded!");
        
        ArchipelagoClient = new ArchipelagoClient();
        SceneManager.sceneLoaded += OnSceneLoaded;
        
        
        var fonts = Resources.LoadAll<STMFontData>("STMFonts");

        foreach (var fontData in fonts)
        {
            Plugin.Logger.LogInfo(
                $"STM Font: {fontData.name} -> {fontData.font?.name}");
        }
    }

    private void OnSceneLoaded(Scene scene, LoadSceneMode mode)
    {
        Logger.LogInfo($"Loaded scene: {scene.name}");
        
        if (scene.name != "MainMenu")
            return;
        
        if (GameObject.Find("ArchipelagoUI") != null)
            return;

        var obj = new GameObject("ArchipelagoUI");
        DontDestroyOnLoad(obj);
        obj.AddComponent<UILoginManager>();

        Logger.LogInfo("UI Created in MainMenu");
    }

    public static void CheckLocation(string locationName)
    {
        if (CheckedLocations.Contains(locationName))
            return;
        if (LocationIds.LocationTable.TryGetValue(locationName, out long id))
        {
            if (ArchipelagoClient.Authenticated)
            {
                ArchipelagoClient.CheckLocation(id);
                CheckedLocations.Add(locationName);
                Logger.LogInfo($"Checking {locationName}");
            }
        }
        else
        {
            Logger.LogWarning($"Unknown location: {locationName}");
        }
    }
    // Print Planet.GetSpeciesList() for each planet
    // Print CampaignBlueprint.GetPlanetsUnlockedAtStart() for each campaign
    // Print MetaProgressManager.GetAllCampaignDatas()
    // foreach (CampaignData allCampaignData in GameManager.instance.metaProgressManager.GetAllCampaignDatas())
    public static void InfoDump()
    {
        // ====================================
        ObjectDatabase database = GameManager.instance.GetObjectDatabase();

        Logger.LogInfo("===== STORY CAMPAIGN RELATIONSHIPS BEGIN =====");

        var campaigns = Traverse.Create(database)
            .Field("allCampaigns")
            .GetValue<List<ObjectDatabase.CampaignReference>>();

        foreach (var campaignRef in campaigns)
        {
            CampaignBlueprint blueprint = campaignRef.campaign;

            if (blueprint == null)
                continue;

            if (blueprint.GetCampaignType() != CampaignBlueprint.CampaignType.Story)
                continue;

            PlayerCharacter character = blueprint.GetPlayerCharacter();

            string characterName =
                character != null
                    ? character.GetCharacterName()
                    : "[NO CHARACTER]";

            Logger.LogInfo("");
            Logger.LogInfo($"CHARACTER: {characterName}");

            Logger.LogInfo("  CONSULTANTS:");

            foreach (var consultant in blueprint.GetStartingConsultants())
            {
                Logger.LogInfo(
                    $"    - {consultant.GetDisplayName()}");
            }

            Logger.LogInfo("  PLANETS:");

            foreach (var planet in blueprint.GetPlanetsUnlockedAtStart())
            {
                Logger.LogInfo(
                    $"    - {planet.GetPlanetName()}");

                foreach (string speciesId in planet.GetSpeciesList())
                {
                    Species species =
                        database.GetSpeciesFromReference(speciesId);

                    string speciesName =
                        species != null
                            ? species.speciesName
                            : speciesId;

                    Logger.LogInfo(
                        $"        * {speciesName}");
                }
            }
        }

        Logger.LogInfo("===== STORY CAMPAIGN RELATIONSHIPS END =====");
        // ====================================
    }
}

public static class Log
{
    private static ManualLogSource _logSource;

    internal static void Init(ManualLogSource logSource)
    {
        _logSource = logSource;
    }

    internal static void Debug(object data) => _logSource.LogDebug(data);
    internal static void Error(object data) => _logSource.LogError(data);
    internal static void Fatal(object data) => _logSource.LogFatal(data);
    internal static void Info(object data) => _logSource.LogInfo(data);
    internal static void Message(object data) => _logSource.LogMessage(data);
    internal static void Warning(object data) => _logSource.LogWarning(data);
}
