namespace SWBTS_AP.LocationData;

public class WealthLocations
{
    internal static readonly long[] WealthMilestones =
    {
        10000,
        100000,
        1000000,
        10000000,
        100000000,
        1000000000
    };
    private static readonly string[] WealthNames =
    {
        "Day Profit: First Profitable Day",
        "Go Bankrupt",
        "Day Profit: Double Your Wealth",
        "Day Profit: Triple Your Wealth",
        "Day Profit: Quintuple Your Wealth",
    };
        
    public static IEnumerable<string> GetLocations()
    {
        foreach (string location in WealthNames)
            yield return location;
        foreach (long wealth in WealthMilestones)
            yield return $"Wealth: Earn {wealth} Credits";
    }
}