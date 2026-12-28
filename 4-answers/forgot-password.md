# I forgot my password, or I lost my recovery words

## Entry for the Help page

**You have the 12 words.** On the lock screen, choose the restore option, type the words and set a new password.

- In the browser where you already used the wallet, it opens again with your accounts.
- In another browser or on another device, it opens empty. This is expected: your accounts are kept only where you added them. Connect them again.

**You know the password but not the words.** Open Settings in the wallet, type your password and write the 12 words down today.

**You have neither.** Nobody can open that wallet, and TensorPass has no copy. Your ChatGPT, Claude or Gemini accounts are not lost, because they belong to their providers. Set up a new wallet and connect them again.

## Why this one

<!-- BEGIN why -->
**4 people** raise it and its **harm is 5**: number 6 of 7.

- **Can the person end up with no answer at all?** The lock screen takes the password or the 12 words, and nothing else ([#1563](https://github.com/tensorpass/aiconnect/issues/1563)).
- **Can they lose something they cannot get back?** Without the words, nobody can open that wallet again.
- **Does a page or a screen tell them something else today?** The Help page says that the wallet opens again with your accounts. In another browser it opens empty ([#1860](https://github.com/tensorpass/aiconnect/issues/1860)).
- **Does the screen leave them without a next step?** The restore screen does not say where the words are, nor what to do without them ([#1563](https://github.com/tensorpass/aiconnect/issues/1563)).

<details><summary>The 4 messages</summary>

- [#247](https://github.com/tensorpass/aiconnect/issues/247) Sync AI Wallet across browsers and devices
- [#627](https://github.com/tensorpass/aiconnect/issues/627) Restore existing Agent from mobile to machine
- [#1563](https://github.com/tensorpass/aiconnect/issues/1563) AI Wallet: a user who forgets the password and never saved the recovery words reaches a dead end with no explanation
- [#1860](https://github.com/tensorpass/aiconnect/issues/1860) Help page doesn't explain why restoring a wallet can leave it empty

</details>
<!-- END why -->

## Where each part comes from

| What it says | Source |
| --- | --- |
| A restore in another browser starts with an empty vault | [Security model, Password and recovery words](https://tensorpass.app/docs/security#password-and-recovery-words) |
| The words are in Settings, behind the password | [The same section](https://tensorpass.app/docs/security#password-and-recovery-words) |
| TensorPass holds no copy | [Help page, I forgot my password](https://tensorpass.app/help) |

## To confirm before publishing

- How someone with neither the password nor the words starts a new wallet in the same browser. [#1563](https://github.com/tensorpass/aiconnect/issues/1563) found no way on the lock screen, and the docs do not say it.
- The [wallet page](https://tensorpass.app/wallet) says that the words restore the wallet on another computer. It could add that the accounts have to be connected again.

## Who asked for it first

[#1860](https://github.com/tensorpass/aiconnect/issues/1860) found that the Help page and the docs say different things, and [#1563](https://github.com/tensorpass/aiconnect/issues/1563) tested the dead end.
