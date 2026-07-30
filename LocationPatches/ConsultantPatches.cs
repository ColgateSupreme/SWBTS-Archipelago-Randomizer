using HarmonyLib;

namespace SWBTS_AP.LocationPatches;

[HarmonyPatch(typeof(GSPreTrading))]
[HarmonyPatch(nameof(GSPreTrading.ChooseConsultant))]
static class ChooseConsultantPatch
{
    static void Postfix(Consultant consultant)
    {
        string hiredConsultantLocation = $"Hire Consultant: {consultant.GetDisplayName()}";
        Plugin.CheckLocation(hiredConsultantLocation);
    }
}