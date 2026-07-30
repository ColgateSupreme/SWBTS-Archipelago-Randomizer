namespace SWBTS_AP.LocationData;

public static class ConsultantLocations
{
    private static readonly List<string> ConsultantNames = new()
    {
        "Representative Bobbo",
        "Chad Shakespeare",
        "Arbiter Filigree",
        "Frickin' Redacted",
        "Confused Jampus",
        "Economic Assessor Lorton",
        "Farmer Popkin",
        "Soup Starstream",
        "SWARM BABY LOVE FOREVER",
        "Weaver",
        "Woohoo Charlie",
        "Thought Leader Yugon",
        "Ex-Cultist Nilla"
    };

    public static IEnumerable<string> GetLocations()
    {
        foreach (string consultant in ConsultantNames)
        {
            yield return $"Hire Consultant: {consultant}";
        }
    }
}