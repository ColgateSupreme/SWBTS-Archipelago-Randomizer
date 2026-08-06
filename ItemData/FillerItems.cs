using System.Collections;
using HarmonyLib;

namespace SWBTS_AP.ItemData;

public class FillerItems
{
    public static void GiveItem(string item)
    {
        switch (item)
        {
            case "Coffee Reimbursement (25 Credits)":
                GiveCredits(25);
                break;

            case "Expense Report (75 Credits)":
                GiveCredits(75);
                break;

            case "Spaceship Parking Validation (100 Credits)":
                GiveCredits(100);
                break;

            case "Pocket Change (250 Credits)":
                GiveCredits(250);
                break;

            case "Found Credits (500 Credits)":
                GiveCredits(500);
                break;

            case "Tax Refund (1,000 Credits)":
                GiveCredits(1000);
                break;

            case "Corporate Subsidy (2,500 Credits)":
                GiveCredits(2500);
                break;

            case "Bank Heist (5,000 Credits)":
                GiveCredits(5000);
                break;
            default:
                ArchipelagoConsole.LogMessage("Filing Paperwork...");
                ArchipelagoConsole.LogMessage("Nothing Happened!");
                break;
        }
    }

    private static readonly Queue<int> PendingCredits = new();
    private static bool processingCredits;
    private static void GiveCredits(int amount)
    {
        // assign to queue and try to give credits.
        // if no campaign is active, wait
        PendingCredits.Enqueue(amount);
        
        var campaign = GameManager.instance.campaignManager.GetActiveCampaign();
        if (campaign != null && !processingCredits)
        {
            GameManager.instance.StartCoroutine(FlushPendingCreditsNextFrame());
        }
    }
    private static void FlushPendingCredits()
    {
        var campaign = GameManager.instance.campaignManager.GetActiveCampaign();
        if (campaign == null)
            return;
        if (processingCredits)
            return;
        
        GameManager.instance.StartCoroutine(FlushPendingCreditsNextFrame());
    }

    private static IEnumerator FlushPendingCreditsNextFrame()
    {
        processingCredits = true;
        yield return null;
        while (PendingCredits.Count > 0)
        {
            int amount = PendingCredits.Dequeue();
            var campaign = GameManager.instance.campaignManager.GetActiveCampaign();
            campaign.ChangeMoney(amount);
            yield return null; // Wait a frame between adding each chunk of credits so we don't overwhelm the game and cause random crashes/desyncs
        }
        processingCredits = false;
    }

    [HarmonyPatch(typeof(CampaignState), "AdvanceDay")]
    public static class AdvanceDayCampaignPatch
    {
        public static void Postfix()
        {
            FlushPendingCredits();
        }
    }
}