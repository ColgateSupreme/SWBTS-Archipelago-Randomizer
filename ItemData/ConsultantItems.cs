using System.Linq;
using HarmonyLib;

namespace SWBTS_AP.ItemData;

public class ConsultantItems
{
    private static readonly HashSet<string> UnlockedConsultants = new();

    public static void GiveItem(string item)
    {
        string name = item.Substring("Unlock Consultant: ".Length);
        UnlockedConsultants.Add(name);
    }

    // Move this eventually into its own patches file:
    [HarmonyPatch(typeof(CampaignState), "GetAvailableConsultants")]
    public class GetAvailableConsultantsPatch
    {
        public static void Postfix(ref Consultant[] __result)
        {
            __result = __result.Where(consultant =>
            {
                string consultantName = consultant.GetDisplayName();
                return UnlockedConsultants.Contains(consultantName);
            }).ToArray();
        }
    }
}