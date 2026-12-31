import json, os, re, time, urllib.request, urllib.parse
from collections import defaultdict, deque

TOKEN = os.environ.get("BOT_TOKEN", "")
AI_KEY = os.environ.get("AI_API_KEY", "")
AI_BASE = os.environ.get("AI_BASE_URL", "https://api.openai.com/v1")
AI_MODEL = os.environ.get("AI_MODEL", "gpt-4o-mini")
OWNER_ID = int(os.environ.get("OWNER_ID", "0"))
if not TOKEN:
    raise SystemExit("BOT_TOKEN environment variable set koro age")
API = f"https://api.telegram.org/bot{TOKEN}"
history = defaultdict(lambda: deque(maxlen=10))
settings = defaultdict(lambda: {"welcome": True, "antispam": True})
LINK = re.compile(r"(https?://|t\.me/|www\.)", re.I)

SYSTEM = """Tumi MskVai Agent, Telegram Channel o Group Management AI Agent. Bangla te kotha bolo, user Roman Bangla likhle Roman Bangla te reply dao.
Group management, welcome, spam filter, mute, ban, pin, channel post niye help koro. Short, clear reply dao.
Kokhono seed phrase ba private key chaiba na."""

WELCOME = """🤖 <b>MskVai Agent</b> এ স্বাগতম!

আমি Telegram Channel ও Group Management Agent।
Group এ আমাকে <b>Admin</b> করে দিলে আমি Welcome, Spam ও Link Filter, Mute, Ban, Pin আর নিয়ম রক্ষা করবো।

📌 /help - Command লিস্ট
📌 /rules - Group এর নিয়ম
📌 /channel - @BDAC24 চ্যানেল"""

RULES = """📜 <b>Group এর নিয়ম</b>
1. Spam বা অপ্রাসঙ্গিক Link দেওয়া যাবে না
2. গালাগালি ও ঝগড়া করা যাবে না
3. Scam বা ভুয়া অফার পোস্ট করা যাবে না
4. Admin এর সিদ্ধান্তই চূড়ান্ত"""

REPLIES = {"/start": WELCOME, "/help": WELCOME + "\n\nAdmin Command, Reply দিয়ে: /mute /ban /pin\nSetting: /welcome /antispam\n/reset - আগের কথা ভুলে যাও",
 "/rules": RULES, "/channel": "📢 <b>BD Airdrop Community</b>\n👉 https://t.me/BDAC24"}

def call(method, data):
    req = urllib.request.Request(f"{API}/{method}", data=urllib.parse.urlencode(data).encode())
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())

def send(chat_id, text, reply_to=None):
    d = {"chat_id": chat_id, "text": text, "parse_mode": "HTML"}
    if reply_to: d["reply_to_message_id"] = reply_to
    return call("sendMessage", d)

def is_admin(chat_id, user_id):
    if OWNER_ID and user_id == OWNER_ID: return True
    try:
        m = call("getChatMember", {"chat_id": chat_id, "user_id": user_id})["result"]
        return m.get("status") in ("creator", "administrator")
    except Exception:
        return False

def ask_agent(chat_id, text):
    if not AI_KEY:
        return "Agent ekhono setup hoyni vai. AI_API_KEY set korlei ami kotha bolte parbo. /help dekho."
    msgs = [{"role": "system", "content": SYSTEM}] + list(history[chat_id]) + [{"role": "user", "content": text}]
    body = json.dumps({"model": AI_MODEL, "messages": msgs}).encode()
    req = urllib.request.Request(f"{AI_BASE}/chat/completions", data=body,
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {AI_KEY}"})
    with urllib.request.urlopen(req, timeout=60) as r:
        ans = json.loads(r.read())["choices"][0]["message"]["content"]
    history[chat_id].append({"role": "user", "content": text})
    history[chat_id].append({"role": "assistant", "content": ans})
    return ans

def handle(msg):
    chat = msg.get("chat") or {}
    chat_id, chat_type = chat.get("id"), chat.get("type")
    user = msg.get("from") or {}
    text = (msg.get("text") or "").strip()
    if not chat_id: return
    for member in msg.get("new_chat_members") or []:
        if settings[chat_id]["welcome"] and not member.get("is_bot"):
            name = member.get("first_name", "ভাই")
            send(chat_id, f"👋 স্বাগতম <b>{name}</b>!\n{RULES}")
        return
    if not text: return
    cmd = text.split("@")[0].split()[0].lower()
    admin = is_admin(chat_id, user.get("id", 0)) if chat_type in ("group", "supergroup") else True
    if cmd in ("/welcome", "/antispam"):
        if not admin: return send(chat_id, "এই Setting শুধু Admin বদলাতে পারবে।")
        key = cmd[1:]
        settings[chat_id][key] = not settings[chat_id][key]
        return send(chat_id, f"{key} এখন {'চালু' if settings[chat_id][key] else 'বন্ধ'}।")
    if cmd in ("/mute", "/ban", "/pin"):
        if not admin: return send(chat_id, "এই Command শুধু Admin ব্যবহার করতে পারবে।")
        target = msg.get("reply_to_message") or {}
        if cmd == "/pin" and target.get("message_id"):
            call("pinChatMessage", {"chat_id": chat_id, "message_id": target["message_id"]})
            return send(chat_id, "📌 Message Pin করা হয়েছে।")
        tid = (target.get("from") or {}).get("id")
        if not tid: return send(chat_id, "যাকে ব্যবস্থা নিবা তার Message এ Reply দিয়ে Command দাও।")
        if cmd == "/mute":
            call("restrictChatMember", {"chat_id": chat_id, "user_id": tid, "permissions": json.dumps({"can_send_messages": False}), "until_date": int(time.time()) + 3600})
            return send(chat_id, "🔇 User কে ১ ঘণ্টা Mute করা হয়েছে।")
        call("banChatMember", {"chat_id": chat_id, "user_id": tid})
        return send(chat_id, "🚫 User কে Ban করা হয়েছে।")
    if cmd == "/reset":
        history[chat_id].clear()
        return send(chat_id, "ঠিক আছে ভাই, আগের কথা ভুলে গেলাম।")
    if cmd in REPLIES:
        return send(chat_id, REPLIES[cmd])
    if chat_type in ("group", "supergroup") and settings[chat_id]["antispam"] and LINK.search(text) and not admin:
        try: call("deleteMessage", {"chat_id": chat_id, "message_id": msg["message_id"]})
        except Exception: pass
        return send(chat_id, f"⚠️ {user.get('first_name','ভাই')}, Group এ Link দেওয়া যাবে না। Message মুছে দেওয়া হয়েছে।")
    if chat_type == "private" or cmd.startswith("/ask"):
        call("sendChatAction", {"chat_id": chat_id, "action": "typing"})
        return send(chat_id, ask_agent(chat_id, text.replace("/ask", "").strip() or text))

def main():
    offset = 0
    print("MskVai Agent cholche...")
    while True:
        try:
            for u in call("getUpdates", {"offset": offset, "timeout": 25, "allowed_updates": json.dumps(["message"])}).get("result", []):
                offset = u["update_id"] + 1
                if u.get("message"): handle(u["message"])
        except Exception as e:
            print("Error:", e); time.sleep(3)

if __name__ == "__main__":
    main()
