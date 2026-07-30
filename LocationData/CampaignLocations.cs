namespace SWBTS_AP.LocationData;

public class CampaignLocationData
{
    public string DisplayName { get; set; }
    public int DaysInCampaign { get; set; }
}

public class CampaignLocations
{
    public static readonly Dictionary<string, CampaignLocationData> Campaigns = new()
    {
        ["DEMO CAMPAIGN 1"] = new()
        {
            DisplayName = "Pixem",
            DaysInCampaign = 4
        },
        ["DEMO CAMPAIGN 2"] = new()
        {
            DisplayName = "Mr. Zip It",
            DaysInCampaign = 7
        },
        ["CAMPAIGNB"] = new()
        {
            DisplayName = "Wenbill",
            DaysInCampaign = 6
        },
        ["CAMPAIGNC"] = new()
        {
            DisplayName = "Holmit Miskie",
            DaysInCampaign = 8
        },
        ["CAMPAIGND"] = new()
        {
            DisplayName = "Nuria Voll",
            DaysInCampaign = 7
        },
        ["CAMPAIGNE"] = new()
        {
            DisplayName = "Rep. Hoddle",
            DaysInCampaign = 8
        },
        ["CAMPAIGNG"] = new()
        {
            DisplayName = "B'ho Maximum",
            DaysInCampaign = 7
        },
        ["CAMPAIGNH"] = new()
        {
            DisplayName = "Fulds",
            DaysInCampaign = 8
        },
        ["CAMPAIGNJ"] = new()
        {
            DisplayName = "Avett Clime",
            DaysInCampaign = 7
        },
        ["CAMPAIGNL"] = new()
        {
            DisplayName = "Citizen Grumble",
            DaysInCampaign = 9
        },
        ["CAMPAIGNI"] = new()
        {
            DisplayName = "Wengrave Shup",
            DaysInCampaign = 10
        },
        ["CAMPAIGNK"] = new()
        {
            DisplayName = "xX_Terror23_Xx",
            DaysInCampaign = 5
        },
        ["CAMPAIGNM"] = new()
        {
            DisplayName = "Wenbill's Nightmare",
            DaysInCampaign = 10
        },
        ["CAMPAIGNF"] = new()
        {
            DisplayName = "Grob Olk",
            DaysInCampaign = 7
        },
    };
    
    public static IEnumerable<string> GetLocations()
    {
        foreach (var campaign in Campaigns.Values)
        {
            for (int day = 1; day < campaign.DaysInCampaign; day++)
            {
                yield return
                    $"Complete Day {day} ({campaign.DisplayName})";
            }
            yield return
                $"Win Campaign ({campaign.DisplayName})";
            yield return
                $"Bronze Trophy ({campaign.DisplayName})";
            yield return
                $"Silver Trophy ({campaign.DisplayName})";
            yield return
                $"Gold Trophy ({campaign.DisplayName})";
        }
    }
}