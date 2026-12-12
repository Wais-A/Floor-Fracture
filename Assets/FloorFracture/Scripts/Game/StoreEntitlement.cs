using Oculus.Platform;
using UnityEngine;

namespace FloorFracture
{
    // Meta Horizon Store requirement (VRC.Quest.Security.1): confirm the player owns the app within 10 s of launch, and quit if not.
    static class StoreEntitlement
    {
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.BeforeSceneLoad)]
        static void Check()
        {
            // Editor and development builds are sideloaded and have no store entitlement.
            if (UnityEngine.Application.isEditor || Debug.isDebugBuild) return;
            try
            {
                Core.AsyncInitialize().OnComplete(init =>
                {
                    if (init.IsError) Fail("Platform initialisation", init);
                    else Entitlements.IsUserEntitledToApplication().OnComplete(entitled =>
                    {
                        if (entitled.IsError) Fail("Entitlement check", entitled);
                        else Debug.Log("[Floor Fracture] Store entitlement confirmed.");
                    });
                });
            }
            catch (UnityException e)
            {
                Debug.LogError($"[Floor Fracture] Platform initialisation threw: {e.Message}");
                UnityEngine.Application.Quit();
            }
        }

        static void Fail(string step, Message message)
        {
            Debug.LogError($"[Floor Fracture] {step} failed: {message.GetError()?.Message}");
            UnityEngine.Application.Quit();
        }
    }
}
