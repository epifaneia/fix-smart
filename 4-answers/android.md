# How do I use my AI on an Android phone?

## Entry for the Help page

1. Install the free TensorPass app from Google Play. It needs Android 10 or later.
2. Open the app and add your AI account.
3. Go back to the site in Chrome, open its chat and tap **Use TensorPass**.
4. When Chrome asks to let the site access other apps and services on this device, tap **Allow**. That is how the page reaches the app on your phone.
5. The first time, the app asks where to open the site. Choose **Stay in Chrome** and approve the site. You go back to the page as you left it.

If you tapped Block, open Chrome's menu, then Site controls, then Permissions, and allow **Apps on device**.

In Firefox for Android, add AI Wallet from Firefox Add-ons instead.

## Why this one

<!-- BEGIN why -->
**13 people** raise it and its **harm is 3**: number 3 of 7.

- **Can the person end up with no answer at all?** After Block in Chrome's prompt, the page cannot reach the app ([#188](https://github.com/tensorpass/aiconnect/issues/188)).
- **Does a page or a screen tell them something else today?** The Help page says version 0.2.1. Google Play had 0.2.6 on 25 December ([#1427](https://github.com/tensorpass/aiconnect/issues/1427)).
- **Does the screen leave them without a next step?** After Block, the invitation that follows the free answers shows no way back to the app ([#1543](https://github.com/tensorpass/aiconnect/issues/1543)).

<details><summary>The 13 messages</summary>

- [#175](https://github.com/tensorpass/aiconnect/issues/175) Docs: clarify what visitors on Safari and Android see today
- [#188](https://github.com/tensorpass/aiconnect/issues/188) Android: after a visitor taps Block on Chrome's "access other apps and services on this device" prompt, Use TensorPass can never connect, and the page doesn't say why
- [#244](https://github.com/tensorpass/aiconnect/issues/244) Android: Repeated “Use TensorPass” taps show duplicate notifications and leave chat disconnected
- [#401](https://github.com/tensorpass/aiconnect/issues/401) New Android user: README and site do not explain in plain words what to install, where AI Connect works, or why Ask TensorPass asks to sign in
- [#554](https://github.com/tensorpass/aiconnect/issues/554) Docs: README quick-start steps don't mention Android
- [#667](https://github.com/tensorpass/aiconnect/issues/667) Docs & README parity: Add Android Google Play support to README and sync Nous Portal in docs
- [#1357](https://github.com/tensorpass/aiconnect/issues/1357) Ask TensorPass on Android: the button goes to Google Play and there is no way to try the site if the app cannot be installed
- [#1427](https://github.com/tensorpass/aiconnect/issues/1427) Help, Home and five other pages say Google Play has the Android app at 0.2.1, but it has 0.2.6
- [#1514](https://github.com/tensorpass/aiconnect/issues/1514) Android Chrome onboarding: mention installing the TensorPass app first and allowing device app access
- [#1537](https://github.com/tensorpass/aiconnect/issues/1537) Android install FAQ does not mention Firefox for Android
- [#1543](https://github.com/tensorpass/aiconnect/issues/1543) On Android, the invitation after the free answers drops the "tap Allow" line, and after Block it offers no way back to the TensorPass app
- [#1545](https://github.com/tensorpass/aiconnect/issues/1545) Support diagnostics for Android visitors who block local access or do not install the app
- [#1564](https://github.com/tensorpass/aiconnect/issues/1564) docs: Add a quickstart note for mobile-only builders testing AI Connect on Android

</details>
<!-- END why -->

## Where each part comes from

| What it says | Source |
| --- | --- |
| The app, Android 10, Use TensorPass, the Allow prompt, Stay in Chrome and the way back after Block | [Phones, Android](https://tensorpass.app/docs/phones#android) |
| The words on the screen | [`pickerMessages.ts`](https://github.com/tensorpass/aiconnect/blob/main/packages/react/src/pickerMessages.ts) |
| Firefox for Android | [Download page](https://tensorpass.app/download#firefox-title) |

## To confirm before publishing

- The Help page gives version 0.2.1, and [#1427](https://github.com/tensorpass/aiconnect/issues/1427) found 0.2.6 on Google Play. An entry without a version number does not go out of date.

## Who asked for it first

[#1514](https://github.com/tensorpass/aiconnect/issues/1514) asked for the Allow step, [#1537](https://github.com/tensorpass/aiconnect/issues/1537) for Firefox, and [#401](https://github.com/tensorpass/aiconnect/issues/401) for plain words about what to install.
