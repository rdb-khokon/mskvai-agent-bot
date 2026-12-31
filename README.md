# 🤖 MskVai Agent

An open source AI Agent bot for Telegram Channel and Group Management.

![MskVai Agent Logo](mskvai-agent-logo.jpg)

## ✨ What the bot does

- Sends a Welcome Message when a new member joins a group
- Deletes spam and irrelevant links
- Lets admins use `/mute`, `/ban` and `/pin` by replying to a message
- Shows group rules with `/rules`
- Toggle settings with `/welcome` and `/antispam`
- Replies like an agent in private chat
- Helps with Channel Management

## 🚀 How to run

### Easy way, Browser Runner

Open `MskVai-Agent-Runner.html` in your browser, paste your bot API Token from BotFather, and press the start button. The bot stays live while the tab is open.

### Run with Python

1. Get your bot Token from BotFather. Never share it and never commit it to GitHub.
2. Set the Token in your terminal.

Windows:
```bat
set BOT_TOKEN=your_token
set AI_API_KEY=your_ai_key
python bot.py
```

Linux:
```bash
export BOT_TOKEN=your_token
export AI_API_KEY=your_ai_key
python3 bot.py
```

3. Add the bot to your Group or Channel and give it Admin permission. Management features need Admin rights.

## 📌 Commands

| Command | What it does |
|---|---|
| `/start` | Start the agent |
| `/help` | Help and command list |
| `/rules` | Show group rules |
| `/welcome` | Toggle Welcome Message |
| `/antispam` | Toggle Spam and Link Filter |
| `/mute` | Mute a user, by reply |
| `/ban` | Ban a user, by reply |
| `/pin` | Pin a message, by reply |
| `/channel` | BD Airdrop Community channel |
| `/reset` | Forget previous conversation |

## 🤝 Open Source, everyone can contribute

This project is fully open source under the MIT License.

1. Fork this repository
2. Make your change in a new branch
3. Test with your own bot Token, never commit a Token
4. Open a Pull Request

See [CONTRIBUTING.md](CONTRIBUTING.md) for details.

## ⚠️ Safety

- A Bot Token is like a password, never share it
- If a Token leaks, revoke it in BotFather and create a new one
- Never give anyone your Seed Phrase or Private Key

## 📢 Channel

BD Airdrop Community: https://t.me/BDAC24

## 📄 License

MIT License, see [LICENSE](LICENSE).
