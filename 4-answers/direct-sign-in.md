# I signed in on the site, without AI Wallet. Who can read my sign in?

## Entry for the Help page

When you choose Sign in with OpenRouter or Sign in with TensorPass, the site keeps that sign in in your browser, and the site's own scripts can read it. The site never sees your password. Use this option only on a site you trust.

To end it, open the account menu of the chat and choose Sign out. OpenRouter's key keeps working after that, until you delete it on [your OpenRouter keys page](https://openrouter.ai/settings/keys) or 30 days pass.

With AI Wallet, your accounts stay in the wallet, and no site can read them.

## Why this one

<!-- BEGIN why -->
**3 people** raise it and its **harm is 4**: number 7 of 7.

- **Can they share something private, or leave an access open, without knowing it?** The site's scripts can read the sign in. An OpenRouter key works until it is deleted or 30 days pass ([#772](https://github.com/tensorpass/aiconnect/issues/772), [#775](https://github.com/tensorpass/aiconnect/issues/775)).
- **Can they pay or spend more than they need to?** Whoever holds that key can spend the visitor's credits.
- **Does a page or a screen tell them something else today?** The one line of the Help page about it says that a site cannot read a key, which holds for AI Wallet only.

<details><summary>The 3 messages</summary>

- [#16](https://github.com/tensorpass/aiconnect/issues/16) Signing out of OpenRouter leaves the key active with no notice to the visitor
- [#772](https://github.com/tensorpass/aiconnect/issues/772) Connect window: explain in plain language how the wallet and sign-in paths differ on where the credential lives
- [#775](https://github.com/tensorpass/aiconnect/issues/775) Clarify credential visibility in the FAQ for direct website sign-ins

</details>
<!-- END why -->

## Where each part comes from

| What it says | Source |
| --- | --- |
| Where the sign in is kept and who can read it | [Security model, Web accounts](https://tensorpass.app/docs/security#web-accounts-used-without-the-extension) |
| Signing out, and the key that keeps working | [Web accounts, Sign out](https://tensorpass.app/docs/providers/web-accounts#sign-out) |
| The site never sees the password | [README, Can my site see the visitor's API key or password?](https://github.com/tensorpass/aiconnect#can-my-site-see-the-visitors-api-key-or-password) |

## To confirm before publishing

- Nothing open. The team decided to keep this difference out of the connect window ([#772](https://github.com/tensorpass/aiconnect/issues/772)); this entry only adds it to the Help page.

## Who asked for it first

[#775](https://github.com/tensorpass/aiconnect/issues/775) asked for it in the README, where it is today.
