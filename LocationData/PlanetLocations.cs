namespace SWBTS_AP.LocationData;

public class PlanetLocations
{
    private static readonly List<string> PlanetNames = new()
    {
        "AOR286-4",
        "Cantor Vantis",
        "Gooble Gibby",
        "Infernus Axion",
        "MONTO CLASSICA MXV",
        "Rimos-7",
        "Sequa Lux"
    };

    public static IEnumerable<string> GetLocations()
    {
        foreach (string planet in PlanetNames)
        {
            yield return $"Visit Planet: {planet}";
        }
    }
}