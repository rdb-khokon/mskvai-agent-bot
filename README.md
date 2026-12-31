# 🤖 MskVai Agent

Telegram Channel ও Group Management এর জন্য Open Source AI Agent Bot, বাংলায়।

![MskVai Agent Logo](mskvai-agent-logo.jpg)

## ✨ বটটা কী করে

- Group এ নতুন সদস্য এলে Welcome Message দেয়
- Spam আর অপ্রাসঙ্গিক Link মুছে দেয়
- Admin রা Reply দিয়ে `/mute`, `/ban`, `/pin` করতে পারে
- `/rules` লিখলে Group এর নিয়ম দেখায়
- `/welcome` আর `/antispam` দিয়ে Setting চালু বা বন্ধ করা যায়
- Private Chat এ বাংলায় Agent এর মতো উত্তর দেয়
- Channel Management এ সাহায্য করে

## 🚀 চালু করার নিয়ম

### সহজ উপায়, Browser Runner

`MskVai-Agent-Runner.html` ফাইলটা Browser এ খোলো, BotFather থেকে নিজের বটের API Token বসাও, বট চালু করো বাটনে চাপ দাও। Tab খোলা থাকলেই বট Live থাকবে।

### Python দিয়ে চালানো

1. BotFather থেকে নিজের বটের Token নাও। Token কাউকে দিবা না, GitHub এ তুলবা না।
2. Terminal এ Token বসাও।

Windows:
```bat
set BOT_TOKEN=তোমার_token
set AI_API_KEY=তোমার_ai_key
python bot.py
```

Linux:
```bash
export BOT_TOKEN=তোমার_token
export AI_API_KEY=তোমার_ai_key
python3 bot.py
```

3. Group বা Channel এ বট Add করে Admin Permission দাও। Admin না করলে Management কাজ করবে না।

## 📌 Command লিস্ট

| Command | কাজ |
|---|---|
| `/start` | Agent শুরু করো |
| `/help` | সাহায্য ও Command লিস্ট |
| `/rules` | Group এর নিয়ম দেখো |
| `/welcome` | Welcome Message চালু বা বন্ধ |
| `/antispam` | Spam ও Link Filter চালু বা বন্ধ |
| `/mute` | User কে Mute করো, Reply দিয়ে |
| `/ban` | User কে Ban করো, Reply দিয়ে |
| `/pin` | Message Pin করো, Reply দিয়ে |
| `/channel` | BD Airdrop Community চ্যানেল |
| `/reset` | আগের কথা ভুলে যাও |

## 🤝 Open Source, সবাই আপডেট করতে পারো

এই Project সম্পূর্ণ Open Source, MIT License এর আওতায়।

1. Repository Fork করো
2. নতুন Branch এ তোমার পরিবর্তন করো
3. নিজের বটের Token দিয়ে পরীক্ষা করো, Token Commit করবা না
4. Pull Request পাঠাও

বিস্তারিত [CONTRIBUTING.md](CONTRIBUTING.md) ফাইলে আছে।

## ⚠️ সতর্কতা

- Bot Token পাসওয়ার্ডের মতো, কাউকে দিবা না
- Token ফাঁস হলে BotFather থেকে Revoke করে নতুন Token বানাও
- Seed Phrase বা Private Key কখনো কাউকে দিবা না

## 📢 Channel

BD Airdrop Community: https://t.me/BDAC24

## 📄 License

MIT License, বিস্তারিত [LICENSE](LICENSE) ফাইলে।
