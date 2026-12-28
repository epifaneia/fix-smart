# Where did my conversation go?

## Entry for the Help page

The chat keeps your conversation while its tab is open, also when you reload or move to another page of the site.

- **It looks empty after a reload:** connect your AI or unlock AI Wallet. The conversation comes back once you are connected with the same account.
- **You closed the tab:** open it again with Ctrl+Shift+T, or Cmd+Shift+T on a Mac.
- **You pressed New chat, signed out or disconnected the site:** the conversation is erased, and there is no copy. Copy what you want to keep before you do it.

## Where each part comes from

| What it says | Source |
| --- | --- |
| How long it is kept, what erases it, and the tab opened again | [Modules, The conversation follows the visitor](https://tensorpass.app/docs/modules#the-conversation-follows-the-visitor) |

## To confirm before publishing

- [#1871](https://github.com/tensorpass/aiconnect/issues/1871), of 28 December, loses the conversation after a reload once the free answers are used. By the docs it should come back when the visitor connects. I have not tested it.

## Who asked for it first

[#241](https://github.com/tensorpass/aiconnect/issues/241) and [#788](https://github.com/tensorpass/aiconnect/issues/788) reported the lost conversations that are fixed today. [#930](https://github.com/tensorpass/aiconnect/issues/930) reported the New chat button.
