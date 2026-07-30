using System.Globalization;
using HarmonyLib;

namespace SWBTS_AP.LocationPatches;

[HarmonyPatch(typeof(MetaProgressManager))]
[HarmonyPatch(nameof(MetaProgressManager.MarkLifeEventAsViewed))]
static class MarkLifeEventAsViewedPatch
{
    static void Postfix(LifeEvent lifeEvent)
    {
        string checkedEventName = CultureInfo.CurrentCulture.TextInfo.ToTitleCase(
            lifeEvent.eventText.ToString().ToLowerInvariant()).Trim();
        string checkedEventLocation = $"See Life Event: {checkedEventName}";
        Plugin.CheckLocation(checkedEventLocation);
    }
}