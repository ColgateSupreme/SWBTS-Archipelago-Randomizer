namespace SWBTS_AP.LocationData;

public class SpeciesLocations
{
    private static readonly List<string> SpeciesNames = new()
    {
        "Fuzz",
        "Gel",
        "Greyling",
        "Insectoid",
        "Tentaculoid",
        "Flatwing",
        "Organic",
        "Robot",
        "Igneous"
    };

    public static IEnumerable<string> GetLocations()
    {
        foreach (string species in SpeciesNames)
        {
            yield return $"Trade Species: {species}";
        }
    }
}