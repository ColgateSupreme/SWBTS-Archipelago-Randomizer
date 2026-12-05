using System;
using System.Collections.Generic;
using Archipelago.MultiClient.Net.BounceFeatures.DeathLink;
using BepInEx;
using HarmonyLib;
using Random = System.Random;

namespace SWBTS_AP;

public class DeathLinkHandler
{
    private static bool deathLinkEnabled;
    private string slotName;
    private readonly DeathLinkService service;
    private readonly Queue<DeathLink> deathLinks = new();
    private readonly Random random = new();
    private static bool deathLinkTriggered = false;
    private static DeathLinkHandler instance;
    private static UIPortfolioScreenLoans deathInstance;

    /// <summary>
    /// instantiates our death link handler, sets up the hook for receiving death links, and enables death link if needed
    /// </summary>
    /// <param name="deathLinkService">The new DeathLinkService that our handler will use to send and
    /// receive death links</param>
    /// <param name="enableDeathLink">Whether we should enable death link or not on startup</param>
    public DeathLinkHandler(DeathLinkService deathLinkService, string name, bool enableDeathLink = false)
    {
        instance = this;
        service = deathLinkService;
        service.OnDeathLinkReceived += DeathLinkReceived;
        slotName = name;
        deathLinkEnabled = enableDeathLink;

        if (deathLinkEnabled)
        {
            service.EnableDeathLink();
        }
    }

    /// <summary>
    /// enables/disables death link
    /// </summary>
    public void ToggleDeathLink()
    {
        deathLinkEnabled = !deathLinkEnabled;

        if (deathLinkEnabled)
        {
            service.EnableDeathLink();
        }
        else
        {
            service.DisableDeathLink();
        }
    }

    /// <summary>
    /// what happens when we receive a deathLink
    /// </summary>
    /// <param name="deathLink">Received Death Link object to handle</param>
    private void DeathLinkReceived(DeathLink deathLink)
    {
        deathLinks.Enqueue(deathLink);
        
        Plugin.Logger.LogDebug(deathLink.Cause.IsNullOrWhiteSpace()
            ? $"Received Death Link from: {deathLink.Source}"
            : deathLink.Cause);

        //if (GameManager.instance?.campaignManager?.GetActiveCampaign() != null)
            //instance.KillPlayer();
    }

    /// <summary>
    /// can be called when in a valid state to kill the player, dequeueing and immediately killing the player with a
    /// message if we have a death link in the queue
    /// </summary>
    public void KillPlayer()
    {
        //if (deathLinks.Count < 1) return;

        //var deathLink = deathLinks.Dequeue();
        //var cause = deathLink.Cause.IsNullOrWhiteSpace() ? GetDeathLinkCause(deathLink) : deathLink.Cause;
        
        //deathLinkTriggered = true;
        //deathInstance.LoanSharkKillDialogue();
        //deathLinkTriggered = false;
        //Plugin.Logger.LogMessage(cause);
    }

    /// <summary>
    /// returns message for the player to see when a death link is received without a cause
    /// </summary>
    /// <param name="deathLink">death link object to get relevant info from</param>
    /// <returns></returns>
    private string GetDeathLinkCause(DeathLink deathLink)
    {
        return $"Received death from {deathLink.Source}";
    }

    /// <summary>
    /// called to send a death link to the multiworld
    /// </summary>
    public void SendDeathLink()
    {
        try
        {
            if (!deathLinkEnabled) return;

            Plugin.Logger.LogMessage("sharing your death...");
            
            var deathCause = deathMessages[random.Next(deathMessages.Length)];
            var linkToSend = new DeathLink(slotName, deathCause);

            service.SendDeathLink(linkToSend);
        }
        catch (Exception e)
        {
            Plugin.Logger.LogError(e);
        }
    }
    private readonly string[] deathMessages =
    {
        "spent their life's savings on a really nice picture of a monkey",
        "thought DOGECoin would go to the moon",
        "let their new intern use the Baby Trading Command Center",
        "drank Glepple tranquilizer",
        "was sued by HestCorp",
    };
    
    // Send death when campaign ends in failure
    [HarmonyPatch(typeof(CampaignState))]
    [HarmonyPatch(nameof(CampaignState.CreateCompletionState))]
    static class SendDeathlinkPatchPatch
    {
        static void Postfix(CampaignState __instance)
        {
            if (__instance.GetCompletionState() == CampaignState.CompletionState.FailedKilled)
                if (!deathLinkTriggered)
                {
                    instance.SendDeathLink();
                }
        }
    }

    // Try to process any pending kill commands when the day starts
    [HarmonyPatch(typeof(GameState), "IntroTransitionFinished")]
    public static class ReceiveDeathLinkPatch
    {
        public static void Postfix()
        {
            instance.KillPlayer();
        }
    }
}