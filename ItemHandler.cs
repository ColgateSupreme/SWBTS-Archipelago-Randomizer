using SWBTS_AP.ItemData;

namespace SWBTS_AP;

public class ItemHandler
{
    private static readonly Dictionary<string, Action<string>> ItemHandlers = new()
    {
        { "Coffee Reimbursement (25 Credits)", FillerItems.GiveItem },
        { "Expense Report (75 Credits)", FillerItems.GiveItem },
        { "Spaceship Parking Validation (100 Credits)", FillerItems.GiveItem },
        { "Pocket Change (250 Credits)", FillerItems.GiveItem },
        { "Found Credits (500 Credits)", FillerItems.GiveItem },
        { "Tax Refund (1,000 Credits)", FillerItems.GiveItem },
        { "Corporate Subsidy (2,500 Credits)", FillerItems.GiveItem },
        { "Bank Heist (5,000 Credits)", FillerItems.GiveItem },
        { "Administrative Review", FillerItems.GiveItem },
        { "Mandatory Survey", FillerItems.GiveItem },
        { "Additional Paperwork", FillerItems.GiveItem },
        { "Regulatory Compliance Form", FillerItems.GiveItem },
        { "Market Research Questionnaire", FillerItems.GiveItem },
        { "Quarterly Performance Audit", FillerItems.GiveItem },
        { "Interstellar Tax Documentation", FillerItems.GiveItem },

        {"Unlock Campaign: Mr. Zip It", CampaignItems.GiveItem},
        {"Unlock Campaign: Wenbill", CampaignItems.GiveItem},
        {"Unlock Campaign: Holmit Miskie", CampaignItems.GiveItem},
        {"Unlock Campaign: Nuria Voll", CampaignItems.GiveItem},
        {"Unlock Campaign: Rep. Hoddle", CampaignItems.GiveItem},
        {"Unlock Campaign: B'ho Maximum", CampaignItems.GiveItem},
        {"Unlock Campaign: Fulds", CampaignItems.GiveItem},
        {"Unlock Campaign: Avett Clime", CampaignItems.GiveItem},
        {"Unlock Campaign: Citizen Grumble", CampaignItems.GiveItem},
        {"Unlock Campaign: Wengrave Shup", CampaignItems.GiveItem},
        {"Unlock Campaign: xX_Terror23_Xx", CampaignItems.GiveItem},
        {"Unlock Campaign: Wenbill's Nightmare", CampaignItems.GiveItem},
        {"Unlock Campaign: Grob Olk", CampaignItems.GiveItem},

        {"Unlock Planet: Cantor Vantis", PlanetItems.GiveItem},
        {"Unlock Planet: Gooble Gibby", PlanetItems.GiveItem},
        {"Unlock Planet: Infernus Axion", PlanetItems.GiveItem},
        {"Unlock Planet: MONTO CLASSICA MXV", PlanetItems.GiveItem},
        {"Unlock Planet: Rimos-7", PlanetItems.GiveItem},
        {"Unlock Planet: Sequa Lux", PlanetItems.GiveItem},

        {"Unlock Consultant: Representative Bobbo", ConsultantItems.GiveItem},
        {"Unlock Consultant: Chad Shakespeare", ConsultantItems.GiveItem},
        {"Unlock Consultant: Arbiter Filigree", ConsultantItems.GiveItem},
        {"Unlock Consultant: Frickin' Redacted", ConsultantItems.GiveItem},
        {"Unlock Consultant: Confused Jampus", ConsultantItems.GiveItem},
        {"Unlock Consultant: Economic Assessor Lorton", ConsultantItems.GiveItem},
        {"Unlock Consultant: Farmer Popkin", ConsultantItems.GiveItem},
        {"Unlock Consultant: Soup Starstream", ConsultantItems.GiveItem},
        {"Unlock Consultant: SWARM BABY LOVE FOREVER", ConsultantItems.GiveItem},
        {"Unlock Consultant: Weaver", ConsultantItems.GiveItem},
        {"Unlock Consultant: Woohoo Charlie", ConsultantItems.GiveItem},
        {"Unlock Consultant: Thought Leader Yugon", ConsultantItems.GiveItem},
        {"Unlock Consultant: Ex-Cultist Nilla", ConsultantItems.GiveItem},

        {"Static Trap", TrapItems.GiveItem},
        {"Gravity Trap", TrapItems.GiveItem},
        {"Bear Trap", TrapItems.GiveItem},
        {"Panic Sale Trap", TrapItems.GiveItem},
        {"Short Trap", TrapItems.GiveItem},
        
        {"Credit Helper", HelperItems.GiveItem},
        {"Bull Helper", HelperItems.GiveItem},
        
        {"Progressive Inventory Space", InventoryItems.GiveItem},
        {"Progressive Short Capacity", InventoryItems.GiveItem},
    };
    public static void GiveItem(string itemName)
    {
        if (ItemHandlers.TryGetValue(itemName, out var handler))
        {
            handler(itemName);
            return;
        }
        ArchipelagoConsole.LogMessage($"Item {itemName} could not be found. Something went seriously wrong");
    }
}