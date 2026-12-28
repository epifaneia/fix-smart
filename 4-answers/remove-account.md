# I removed an account. Can a site still use my AI?

## Entry for the Help page

Yes, if you have another account in AI Wallet. Removing an account does not switch any site off: the sites that used it move to the account that remains as your default, and their answers count against that one.

To stop a site, open it in AI Wallet and choose Switch off. Any answer in progress stops, and the site has to ask for your approval again.

To take everything back, do both: switch the site off, then remove the account.

## Why this one

<!-- BEGIN why -->
The site can go on using another of your accounts.

<details><summary>The numbers</summary>

**Score 6.6 out of 10**, number 1 of 5.

- **Pain 8** (8, someone else gets in). After an account is removed, its sites go on with the remaining default account, and no message says so (docs_security.txt, failures_en.ts).
- **Complaints 5.4.** 14 people raise it.
- **In the way:** Asking questions never needs it; they must open the wallet and remove something (help.txt).
- **In the way:** Switching the site off, which the connect window and the Help page both name (pickerMessages.ts, help.txt).
- **In the way:** Two things: they remove an account, and the wallet holds another one that the site moves to (docs_security.txt).

</details>

<details><summary>The 14 messages</summary>

- [#230](https://github.com/tensorpass/aiconnect/issues/230) Docs: add a visitor-facing FAQ that sites can copy for their own users
- [#333](https://github.com/tensorpass/aiconnect/issues/333) Plain-language help for visitors who have no AI account
- [#578](https://github.com/tensorpass/aiconnect/issues/578) UX review: first-time connect flow (trust, setup clarity, missing states)
- [#674](https://github.com/tensorpass/aiconnect/issues/674) [Bug] Incorrect empty state after removing the last connected account in Manage
- [#775](https://github.com/tensorpass/aiconnect/issues/775) Clarify credential visibility in the FAQ for direct website sign-ins
- [#965](https://github.com/tensorpass/aiconnect/issues/965) [UX] Manage button opens AI accounts instead of website access settings
- [#1221](https://github.com/tensorpass/aiconnect/issues/1221) Improve user confidence when connecting AI accounts
- [#1236](https://github.com/tensorpass/aiconnect/issues/1236) After Remove in AI Wallet, ChatGPT still lists the connection as "Codex CLI" and device code sign-in stays on, with no notice to the visitor
- [#1315](https://github.com/tensorpass/aiconnect/issues/1315) Growth feedback: homepage doesn't answer "why should a visitor connect their own AI account?"
- [#1624](https://github.com/tensorpass/aiconnect/issues/1624) Help page: "stop a site" steps only mention the side panel, phone users get no steps
- [#1634](https://github.com/tensorpass/aiconnect/issues/1634) First connect: answer cost and privacy before the approval window
- [#1655](https://github.com/tensorpass/aiconnect/issues/1655) Help page: Can a site still use my AI after I remove the account it used?
- [#1666](https://github.com/tensorpass/aiconnect/issues/1666) Visitor FAQ in English, French and Arabic: connect, approve, disconnect, limits
- [#1669](https://github.com/tensorpass/aiconnect/issues/1669) Docs: Add a plain language money and trust explainer for visitors asked to connect their AI

</details>
<!-- END why -->

## Where each part comes from

| What it says | Source |
| --- | --- |
| The sites that used a removed account move to the remaining default account | [Security model, Site approval and revocation](https://tensorpass.app/docs/security#site-approval-and-revocation) |
| Switch off removes the site, stops its answer and brings the approval back | [The same section](https://tensorpass.app/docs/security#site-approval-and-revocation) |

## To confirm before publishing

- The steps in the TensorPass app on a phone, which has no side panel ([#1624](https://github.com/tensorpass/aiconnect/issues/1624)). The docs do not give them.
- After an account is removed from the wallet, ChatGPT still lists the connection as Codex CLI in its own settings ([#1236](https://github.com/tensorpass/aiconnect/issues/1236)). If that is expected, one more line should say where to end it.

## Who asked for it first

[#1655](https://github.com/tensorpass/aiconnect/issues/1655) found the gap and proposed two sentences for the current entry. [#1624](https://github.com/tensorpass/aiconnect/issues/1624) found the one about phones.
