# How do I use my AI on an Android phone?

## Entry for the Help page

1. Install the free TensorPass app from Google Play. It needs Android 10 or later.
2. Open the app and add your AI account.
3. Go back to the site in Chrome, open its chat and tap **Use TensorPass**.
4. When Chrome asks to let the site access other apps and services on this device, tap **Allow**. That is how the page reaches the app on your phone.
5. The first time, the app asks where to open the site. Choose **Stay in Chrome** and approve the site. You go back to the page as you left it.

If you tapped Block, open Chrome's menu, then Site controls, then Permissions, and allow **Apps on device**.

In Firefox for Android, add AI Wallet from Firefox Add-ons instead.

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
