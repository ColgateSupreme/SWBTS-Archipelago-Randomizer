using System;
using System.Collections;
using System.Collections.Concurrent;
using System.Linq;
using System.Text;
using System.Threading;
using Archipelago.MultiClient.Net;
using Archipelago.MultiClient.Net.BounceFeatures.DeathLink;
using Archipelago.MultiClient.Net.Enums;
using Archipelago.MultiClient.Net.Helpers;
using Archipelago.MultiClient.Net.MessageLog.Messages;
using Archipelago.MultiClient.Net.Packets;
using UnityEngine;
using Object = System.Object;

namespace SWBTS_AP;

public class ArchipelagoClient
{
    public const string APVersion = "0.6.7";
    private const string Game = "Space Warlord Baby Trading Simulator";

    public static bool Authenticated;
    private bool attemptingConnection;

    public static ArchipelagoData ServerData = new();
    private DeathLinkHandler DeathLinkHandler;
    private ArchipelagoSession session;
    private readonly ConcurrentQueue<long> locationsToCheck = new();
    public static Dictionary<string, object> SlotData = new();
    public static string seed;
    public static readonly Queue<(long index, string item)> PendingItems = new();

    /// <summary>
    /// call to connect to an Archipelago session. Connection info should already be set up on ServerData
    /// </summary>
    /// <returns></returns>
    public void Connect()
    {
        if (Authenticated || attemptingConnection) return;

        attemptingConnection = true;

        try
        {
            session = ArchipelagoSessionFactory.CreateSession(ServerData.Uri);
            SetupSession();
        }
        catch (Exception e)
        {
            Plugin.Logger.LogError(e);
        }

        TryConnect();
    }

    /// <summary>
    /// add handlers for Archipelago events
    /// </summary>
    private void SetupSession()
    {
        session.MessageLog.OnMessageReceived += OnMessageReceived;
        session.Items.ItemReceived += OnItemReceived;
        session.Socket.ErrorReceived += OnSessionErrorReceived;
        session.Socket.SocketClosed += OnSessionSocketClosed;
    }

    /// <summary>
    /// attempt to connect to the server with our connection info
    /// </summary>
    private void TryConnect()
    {
        try
        {
            // it's safe to thread this function call but unity notoriously hates threading so do not use excessively
            ThreadPool.QueueUserWorkItem(
                _ => HandleConnectResult(
                    session.TryConnectAndLogin(
                        Game,
                        ServerData.SlotName,
                        ItemsHandlingFlags.AllItems,
                        new Version(APVersion),
                        password: ServerData.Password,
                        requestSlotData: ServerData.NeedSlotData
                    )));
        }
        catch (Exception e)
        {
            Plugin.Logger.LogError(e);
            HandleConnectResult(new LoginFailure(e.ToString()));
            attemptingConnection = false;
        }
    }

    /// <summary>
    /// handle the connection result and do things
    /// </summary>
    /// <param name="result"></param>
    private void HandleConnectResult(LoginResult result)
    {
        string outText;
        if (result.Successful)
        {
            var success = (LoginSuccessful)result;

            ServerData.SetupSession(success.SlotData, session.RoomState.Seed);
            seed = session.RoomState.Seed;
            ArchipelagoSaveHelper.ReadSaveData(session.RoomState.Seed);
            Authenticated = true;

            DeathLinkHandler = new(session.CreateDeathLinkService(), ServerData.SlotName);
#if NET35
            session.Locations.CompleteLocationChecksAsync(null, ServerData.CheckedLocations.ToArray());
#else
            session.Locations.CompleteLocationChecksAsync(ServerData.CheckedLocations.ToArray());
#endif
            SlotData = session.DataStorage.GetSlotData();
            
            outText = $"Successfully connected to {ServerData.Uri} as {ServerData.SlotName}!";
            
            ArchipelagoConsole.LogMessage(outText);
            UnityEngine.Object.FindFirstObjectByType<UILoginManager>()?.ToggleUI();
        }
        else
        {
            var failure = (LoginFailure)result;
            outText = $"Failed to connect to {ServerData.Uri} as {ServerData.SlotName}.";
            outText = failure.Errors.Aggregate(outText, (current, error) => current + $"\n    {error}");

            Plugin.Logger.LogError(outText);

            Authenticated = false;
            Disconnect();
        }

        ArchipelagoConsole.LogMessage(outText);
        attemptingConnection = false;
    }

    /// <summary>
    /// something went wrong, or we need to properly disconnect from the server. cleanup and re null our session
    /// </summary>
    public void Disconnect()
    {
        Plugin.Logger.LogDebug("disconnecting from server...");

        if (session == null)
            return;
#if NET35
        session?.Socket.Disconnect();
#else
        session?.Socket.DisconnectAsync();
#endif
        session.MessageLog.OnMessageReceived -= OnMessageReceived;
        session = null;
        Authenticated = false;
    }

    public void SendMessage(string message)
    {
        session.Socket.SendPacketAsync(new SayPacket { Text = message });
    }

    /// <summary>
    /// we received an item so reward it here
    /// </summary>
    /// <param name="helper">item helper which we can grab our item from</param>
    private void OnItemReceived(ReceivedItemsHelper helper)
    {
        Plugin.Logger.LogInfo(
            $"OnItemReceived: helper.Index={helper.Index}, " +
            $"ServerData.Index={ServerData.Index}, " +
            $"LastChecked={Plugin.LastCheckedItemIndex}");
        if (helper.Index <= ServerData.Index) return;
        if (helper.Index <= Plugin.LastCheckedItemIndex)
        {
            helper.DequeueItem(); // stale item, trash it
            return;
        }
        var receivedItem = helper.DequeueItem();
        var itemName = receivedItem.ItemName ?? $"Item: {receivedItem.ItemId}";
        ServerData.Index++;

        // If the save hasn't finished loading, don't add yet!
        if (ArchipelagoSaveHelper.LoadingSave)
        {
            Plugin.Logger.LogInfo("Skipped! Still Loading.");
            PendingItems.Enqueue((helper.Index, itemName));
        }
        else
        {
            Plugin.Logger.LogInfo("Finished loading. Applying Item");
            ItemHandler.GiveItem(itemName);
            Plugin.LastCheckedItemIndex = helper.Index; // For saving
        }
        // if items can be received while in an invalid state for actually handling them, they can be placed in a local
        // queue/collection to be handled later
    }
    
    private void OnMessageReceived(LogMessage message)
    {
        if (message.Parts.Length == 1)
        {
            ArchipelagoConsole.LogMessage(message.Parts[0].Text);
            return;
        }

        StringBuilder builder = new();

        foreach (var part in message.Parts)
        {
            builder.Append($"<color={ArchipelagoConsole.GetColorHex(part.PaletteColor)}>{part.Text}</color>");
        }

        ArchipelagoConsole.LogMessage(builder.ToString());
    }

    /// <summary>
    /// something went wrong with our socket connection
    /// </summary>
    /// <param name="e">thrown exception from our socket</param>
    /// <param name="message">message received from the server</param>
    private void OnSessionErrorReceived(Exception e, string message)
    {
        Plugin.Logger.LogError(e);
        ArchipelagoConsole.LogMessage(message);
    }

    /// <summary>
    /// something went wrong closing our connection. disconnect and clean up
    /// </summary>
    /// <param name="reason"></param>
    private void OnSessionSocketClosed(string reason)
    {
        Plugin.Logger.LogError($"Connection to Archipelago lost: {reason}");
        Disconnect();
    }
    
    public void Release()
    {
        session.SetGoalAchieved();
        session.SetClientState(ArchipelagoClientState.ClientGoal);
    }
        
    public void CheckLocation(long id)
    {
        session.Locations.CompleteLocationChecks(id);
    }
    
    public static void FinishLoading()
    {
        while (PendingItems.Count > 0)
        {
            var (index, item) = PendingItems.Dequeue();
            if (index <= Plugin.LastCheckedItemIndex)
                return;
            ItemHandler.GiveItem(item);
            Plugin.LastCheckedItemIndex = (int)index; // For saving
        }
    }
}