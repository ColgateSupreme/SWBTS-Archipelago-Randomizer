using BepInEx;
using HarmonyLib;
using UnityEngine;
using UnityEngine.PlayerLoop;

namespace SWBTS_AP;

public class UILoginManager : MonoBehaviour
{
    private bool showUI = true;
    private string hostname = "archipelago.gg";
    private string slotName = "";
    private string port = "38281";
    private string password = "";
    private string statusMessage = "";
    private Rect windowRect = new Rect(Screen.width / 2 - 300, Screen.height / 2 - 250, 800, 700);
    private static bool MouseOverWindow;

    // Aesthetic details for the console window
    private static GUIStyle buttonStyle;
    private static GUIStyle labelStyle;
    private static GUIStyle textFieldStyle;
    private static GUIStyle windowStyle;

    private void Awake()
    {
        ArchipelagoConsole.Awake();
    }

    private void SetupStyles()
    {
        Font consoleFont = ArchipelagoConsole.ConsoleFont;

        buttonStyle = new(GUI.skin.button)
        {
            fontSize = 24,
        };
        buttonStyle.font = consoleFont;
        buttonStyle.normal.textColor = Color.white;
        buttonStyle.hover.textColor = Color.white;
        buttonStyle.active.textColor = Color.white;
        buttonStyle.focused.textColor = Color.white;


        labelStyle = new(GUI.skin.label)
        {
            fontSize = 24
        };
        labelStyle.font = consoleFont;
        labelStyle.normal.textColor = Color.white;
        labelStyle.hover.textColor = Color.white;
        labelStyle.active.textColor = Color.white;
        labelStyle.focused.textColor = Color.white;


        textFieldStyle = new(GUI.skin.textField)
        {
            fontSize = 24
        };
        textFieldStyle.font = consoleFont;
        textFieldStyle.normal.textColor = Color.white;
        textFieldStyle.hover.textColor = Color.white;
        textFieldStyle.active.textColor = Color.white;
        textFieldStyle.focused.textColor = Color.white;


        windowStyle = new(GUI.skin.window)
        {
            fontSize = 24
        };
        windowStyle.font = consoleFont;
        windowStyle.normal.textColor = Color.white;
        windowStyle.hover.textColor = Color.white;
        windowStyle.active.textColor = Color.white;
        windowStyle.focused.textColor = Color.white;
        windowStyle.onNormal.textColor = Color.white;
        windowStyle.onHover.textColor = Color.white;
        windowStyle.onActive.textColor = Color.white;
        windowStyle.onFocused.textColor = Color.white;
        windowStyle.normal.background = GUI.skin.box.normal.background;
        windowStyle.hover.background = GUI.skin.box.normal.background;
        windowStyle.active.background = GUI.skin.box.normal.background;
        windowStyle.focused.background = GUI.skin.box.normal.background;
        windowStyle.onNormal.background = GUI.skin.box.normal.background;
        windowStyle.onHover.background = GUI.skin.box.normal.background;
        windowStyle.onActive.background = GUI.skin.box.normal.background;
        windowStyle.onFocused.background = GUI.skin.box.normal.background;
    }

    public void ToggleUI()
    {
        showUI = !showUI;
    }

    private void Update()
    {
        if (Input.GetKeyDown(KeyCode.F1) || Input.GetKeyDown(KeyCode.Backslash))
        {
            ToggleUI();
        }
    }

    private void OnGUI()
    {
        ArchipelagoConsole.OnGUI();

        if (windowStyle == null)
            SetupStyles();
        if (showUI)
        {
            // This currently doesn't work :( fix it! issue with canvas, not UMGUI
            GUI.depth = 100000; // Make sure the window renders before the mouse cursor so there are no weird overlap shenanigans
            windowRect = GUI.Window(0, windowRect, DrawWindow, "Archipelago Connection", windowStyle);
        }
        // Check if the mouse is over an active login window or an active console window
        MouseOverWindow = (windowRect.Contains(Event.current.mousePosition) && showUI) || 
                          ((ArchipelagoConsole.window.Contains(Event.current.mousePosition) || 
                            ArchipelagoConsole.CommandTextRect.Contains(Event.current.mousePosition)) &&
                           !ArchipelagoConsole.Hidden);
        /*/DEBUGGING YAYYYYYYYYYYYYYYYYYY
        Plugin.Logger.LogMessage(
            $"Mouse {Event.current.mousePosition} Window {ArchipelagoConsole.window} Contains {ArchipelagoConsole.window.Contains(Event.current.mousePosition)}"
        );
        // Turn on the native cursor over the window*/
        if (showUI && MouseOverWindow && !Cursor.visible)
            Cursor.visible = true;
        else if ((!showUI || !MouseOverWindow) && Cursor.visible)
            Cursor.visible = false;
    }
    
    private void DrawWindow(int windowID)
    {
        GUILayout.BeginVertical();

        GUILayout.Label("Press F1 to toggle this menu", labelStyle);
        GUILayout.Space(15);

        GUILayout.Label("Hostname:", labelStyle);
        hostname = GUILayout.TextField(hostname, textFieldStyle, GUILayout.Height(40));
        GUILayout.Space(10);

        GUILayout.Label("Port:", labelStyle);
        port = GUILayout.TextField(port, textFieldStyle, GUILayout.Height(40));
        GUILayout.Space(10);

        GUILayout.Label("Slot Name:", labelStyle);
        slotName = GUILayout.TextField(slotName, textFieldStyle, GUILayout.Height(40));
        GUILayout.Space(10);

        GUILayout.Label("Password (optional):", labelStyle);
        password = GUILayout.PasswordField(password, '*', textFieldStyle, GUILayout.Height(40));
        GUILayout.Space(15);

        if (ArchipelagoClient.Authenticated)
        {
            statusMessage = "Connected!";
            if (GUILayout.Button("Disconnect", buttonStyle, GUILayout.Height(40)))
            {
                Plugin.ArchipelagoClient.Disconnect();
            }
        }
        else
        {
            if (GUILayout.Button("Connect", buttonStyle, GUILayout.Height(40)))
            {
                if (string.IsNullOrEmpty(slotName))
                {
                    statusMessage = "Please enter a slot name!";
                }
                else if (int.TryParse(port, out var portNum))
                {
                    statusMessage = "Connecting...";
                    ArchipelagoClient.ServerData.Uri = $"{hostname}:{portNum}";
                    ArchipelagoClient.ServerData.SlotName = slotName;
                    ArchipelagoClient.ServerData.Password = password;
                    Plugin.ArchipelagoClient.Connect();
                }
                else
                {
                    statusMessage = "Invalid port number!";
                }
            }
        }
        
        GUILayout.Space(15);

        if (!string.IsNullOrEmpty(statusMessage))
        {
            GUILayout.Label($"Status: {statusMessage}", labelStyle);
        }

        GUILayout.EndVertical();
        GUI.DragWindow();
    }

    // Make sure we can't accidentally send game inputs while interacting with the UI
    [HarmonyPatch(typeof(InputManager), "Update")]
    public static class InputUpdatePatch
    {
        public static bool Prefix()
        {
            if (MouseOverWindow)
                return false;
            return true;
        }
    }
    // (And prevent button highlights so it looks better)
    [HarmonyPatch(typeof(UIButton), "TryToHighlightWithCursor")]
    public static class UIButtonPatch
    {
        public static bool Prefix()
        {
            if (MouseOverWindow)
                return false;
            return true;
        }
    }

    // Turn off the game cursor when over the window
    [HarmonyPatch(typeof(UIMenuCursor), "ShouldDisplayCursor")]
    public static class UIMenuCursorDisplayPatch
    {
        public static bool Prefix(ref bool __result)
        {
            if (MouseOverWindow)
            {
                __result = false;
                return false;
            }
            return true;
        }
    }
    
    // Stop the native code from fighting to turn off the cursor every frame
    [HarmonyPatch(typeof(UIMenuCursor), "Update")]
    public static class UIMenuCursorPatch
    {
        public static bool Prefix(UIMenuCursor __instance)
        {
            if (MouseOverWindow)
            {
                Traverse.Create(__instance).Method("Refresh").GetValue(); // We can still let it refresh. As a treat.
                return false;
            }
            return true;
        }
    }
}