# Where did my conversation go?

## Entry for the Help page

The chat keeps your conversation while its tab is open, also when you reload or move to another page of the site.

- **It looks empty after a reload:** connect your AI or unlock AI Wallet. The conversation comes back once you are connected with the same account.
- **You closed the tab:** open it again with Ctrl+Shift+T, or Cmd+Shift+T on a Mac.
- **You pressed New chat, signed out or disconnected the site:** the conversation is erased, and there is no copy. Copy what you want to keep before you do it.

## Why this one

<!-- BEGIN why -->
**12 people** raise it and its **harm is 3**: number 5 of 7.

- **Can they lose something they cannot get back?** New chat erases the conversation at one tap, with no copy anywhere ([#930](https://github.com/tensorpass/aiconnect/issues/930), [#1576](https://github.com/tensorpass/aiconnect/issues/1576)).
- **Does the screen leave them without a next step?** No text of the chat says how long the conversation is kept.

<details><summary>The 13 messages</summary>

- [#241](https://github.com/tensorpass/aiconnect/issues/241) A chat starts empty on every page of a site whose links load a new page, such as a WordPress site
- [#246](https://github.com/tensorpass/aiconnect/issues/246) Expose an API for saving and restoring conversations
- [#356](https://github.com/tensorpass/aiconnect/issues/356) persist: a page that loads while AI Wallet is locked forgets the kept conversation, and the unlock does not bring it back
- [#788](https://github.com/tensorpass/aiconnect/issues/788) Free answers: the conversation is not kept for the next page, so a link or a reload empties the chat
- [#820](https://github.com/tensorpass/aiconnect/issues/820) A page given back by Back or Forward shows an old conversation and writes it over the questions asked since
- [#930](https://github.com/tensorpass/aiconnect/issues/930) New chat button is too close to Close - one wrong tap deletes the whole chat
- [#1029](https://github.com/tensorpass/aiconnect/issues/1029) Docs: Add a troubleshooting note for conversation persistence when system prompt changes or duplicate chats appear on one page
- [#1410](https://github.com/tensorpass/aiconnect/issues/1410) On a phone, nothing shows that the chat is still there after the visitor taps a link in an answer
- [#1411](https://github.com/tensorpass/aiconnect/issues/1411) A question the visitor is still typing is lost when the page changes, though the conversation around it is kept
- [#1425](https://github.com/tensorpass/aiconnect/issues/1425) In Safari, leaving the page while an answer is being written loses the visitor's question, where Chrome keeps it
- [#1576](https://github.com/tensorpass/aiconnect/issues/1576) Export the conversation as a Markdown file, downloaded locally by the visitor
- [#1766](https://github.com/tensorpass/aiconnect/issues/1766) A page the browser prerenders opens with an empty chat, and leaving it erases the visitor's conversation
- [#1871](https://github.com/tensorpass/aiconnect/issues/1871) Conversation is gone after reload once free answers are used up

</details>
<!-- END why -->

## Where each part comes from

| What it says | Source |
| --- | --- |
| How long it is kept, what erases it, and the tab opened again | [Modules, The conversation follows the visitor](https://tensorpass.app/docs/modules#the-conversation-follows-the-visitor) |

## To confirm before publishing

- [#1871](https://github.com/tensorpass/aiconnect/issues/1871), of 28 December, loses the conversation after a reload once the free answers are used. By the docs it should come back when the visitor connects. I have not tested it.

## Who asked for it first

[#241](https://github.com/tensorpass/aiconnect/issues/241) and [#788](https://github.com/tensorpass/aiconnect/issues/788) reported the lost conversations that are fixed today. [#930](https://github.com/tensorpass/aiconnect/issues/930) reported the New chat button.
