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
    private static void GiveCredits(int amount)
    {
        // if not in an active campaign, assign to queue and wait until one is active
        // then give credits and dequeue
        var campaign = GameManager.instance.campaignManager.GetActiveCampaign();
        if (campaign != null)
        {
            campaign.ChangeMoney(amount, false);
            //GameManager.instance.soundManager.CreateSound(soundMediumBurst);
        }
        else
        {
            PendingCredits.Enqueue(amount);
        }
    }
    private static void FlushPendingCredits()
    {
        var campaign = GameManager.instance.campaignManager.GetActiveCampaign();
        if (campaign == null)
            return;

        while (PendingCredits.Count > 0)
        {
            int amount = PendingCredits.Dequeue();
            campaign.ChangeMoney(amount, false);
            //GameManager.instance.soundManager.CreateSound(soundMediumBurst);
        }
    }

    [HarmonyPatch(typeof(CampaignData), "SetActiveCampaign")]
    public static class InitializeNewCampaignPatch
    {
        public static void Postfix()
        {
            FlushPendingCredits();
        }
    }
}