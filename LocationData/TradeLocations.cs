namespace SWBTS_AP.LocationData;

public class TradeLocations
{
    public static readonly long[] TradeProfitMilestones =
    {
        1000,
        10000,
        100000,
    };
    public static readonly long[] TradeLossMilestones =
    {
        -1000,
        -10000,
        -100000,
    };

    public static IEnumerable<string> GetLocations()
    {
        foreach (long gain in TradeProfitMilestones)
            yield return $"Trade Profit: Earn {gain} Credits";
        foreach (long loss in TradeLossMilestones)
            yield return $"Trade Loss: Lose {Math.Abs(loss)} Credits";
    }
}