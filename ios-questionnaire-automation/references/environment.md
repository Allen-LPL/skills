# From a Mac to one authorized USB phone

**Host first.** From the skill directory run `python3 scripts/diagnose.py`. Its booleans mean “on PATH”, not “installed correctly”; `pymobiledevice3` is optional. Check `xcode-select -p`, `xcodebuild -version`, `node --version`, `appium --version` and `appium driver list --installed`. Keep paths and raw output local. Use full Xcode with device support for the installed iOS. Check the [XCUITest driver requirements](https://appium.github.io/appium-xcuitest-driver/latest/installation/requirements/) for the matching Appium/Node/Xcode versions before changing anything.

**Provision, with permission.** If needed, install the matching Appium release and run `appium driver install xcuitest` (pin a compatible driver for older Appium). The user opens Xcode to finish setup, connects the unlocked target by USB, trusts the Mac, enables Developer Mode on supported iOS and approves any restart. In Xcode's Devices and Simulators confirm the phone is available over USB. Resolve any other paired devices before proceeding. The user handles all account, trust and elevated prompts privately.

**WDA signing.** Open the driver's bundled project (`appium driver run xcuitest open-wda` on versions that expose it). In Xcode select WebDriverAgentRunner, the authorized phone as destination, the user's development team and an available runner bundle identifier. The user signs in locally if required. Test the runner scheme on that destination. Signing/provisioning failures must be resolved there; never copy certificates, profiles or account details into the skill. End the manual test before letting Appium start WDA.

**RemoteXPC.** Run `appium driver doctor xcuitest` locally. On driver versions supporting the [RemoteXPC registry](https://appium.github.io/appium-xcuitest-driver/latest/guides/remotexpc-tunnels-real-devices/), use its tunnel for iOS 18+. Before creating the session the **user** starts this in their own local terminal with `TARGET_UDID` set locally to the verified phone:

```sh
sudo appium driver run xcuitest tunnel-creation -- --udid "${TARGET_UDID:?select the authorized USB target first}"
```

Confirm the installed driver supports that selector before running; the unqualified command may create tunnels for multiple devices. Wait for the local registry and the target's ready RSD catalog; keep the terminal running. Do not paste registry contents. If the installed tool lacks that flag, stop and consult documentation for that version. Do not assume a `pymobiledevice3` tunnel automatically registers with Appium. On earlier iOS/driver combinations use that release's documented macOS USB/Xcode transport. A new tunnel after session creation requires a new session, not a replay of the previous tap.

**Start.** Choose a free local port; start `appium --address 127.0.0.1 --port 4723 --log-level error` in its own terminal, without file logging. Check `GET http://127.0.0.1:4723/status`. With permission to launch the app, `POST /session` to that server using W3C capabilities like the following. Substitute local values **in memory** (these strings are placeholders). Set `appium:updatedWDABundleId` to the signed WDA identifier if required; do not uninstall/reset the target app to fix session errors.

```json
{"capabilities":{"alwaysMatch":{
  "platformName":"iOS", "appium:automationName":"XCUITest",
  "appium:udid":"<target>", "appium:bundleId":"<authorized app>",
  "appium:noReset":true, "appium:autoAcceptAlerts":false
}}}
```

Keep `value.sessionId` in memory. Read `GET /session/{id}/source` for native XML. If an inspectable WebView is available, select its matching context (`GET /session/{id}/contexts`, `POST /session/{id}/context` with its name) and inspect the current DOM. If inspection isn't supported, use native accessibility plus visible screen evidence, or pause. Never manipulate hidden DOM fields. Use scoped `find_elements`, `is_displayed()`, `is_enabled()` and bounds/hit testing with a compatible WebDriver client; act on the freshly resolved element only. Do not enable page-source-on-error, session recording or verbose client logs.

**Teardown.** `DELETE /session/{id}` for the session you created; on lost connection record “session end unconfirmed”. Stop only your Appium process and have the user stop their tunnel with Ctrl-C. End your WDA test if still running. Verify the owned server/registry ports closed and no owned runner remains active. Discard transient handles and any authorized temporary captures; do not kill other sessions or clear the user's app data. The user decides whether to remove WDA, revoke trust or disable Developer Mode.
