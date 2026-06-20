import os
import json
import uuid
from datetime import datetime, timedelta
import telebot

DB_FILE = "keys_db.json"

def load_db():
    try:
        with open(DB_FILE, 'r') as f:
            return json.load(f)
    except:
        return {}

def save_db(db):
    with open(DB_FILE, 'w') as f:
        json.dump(db, f, indent=4)

def generate_key(jam_aktif=48):
    db = load_db()
    key = str(uuid.uuid4())[:12].upper()
    expired = datetime.now() + timedelta(hours=jam_aktif)
    db[key] = {"expired": expired.isoformat(), "used": False}
    save_db(db)
    return key, expired.strftime("%d-%m-%Y %H:%M")

def list_keys():
    db = load_db()
    if not db:
        return "📭 Belum ada key nih, Bos!"
    pesan = "📋 **Daftar Key Aktif:**\n"
    for k, v in db.items():
        status = "✅ Aktif" if not v["used"] else "❌ Terpakai"
        exp = datetime.fromisoformat(v["expired"]).strftime("%d-%m-%Y %H:%M")
        pesan += f"🔑 `{k}` → {status} (exp: {exp})\n"
    return pesan

TOKEN = os.environ.get("TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "🚀 Hai Bos! Bot key siap dipake!\n📌 /gen 48 → bikin key\n📌 /list → lihat key")

@bot.message_handler(commands=['gen'])
def gen(message):
    try:
        jam = int(message.text.split()[1]) if len(message.text.split()) > 1 else 48
        key, exp = generate_key(jam)
        bot.reply_to(message, f"🔑 Key Baru: `{key}`\n⏳ Berlaku: `{exp}`")
    except:
        bot.reply_to(message, "⚠️ Format: `/gen 24`")

@bot.message_handler(commands=['list'])
def list_cmd(message):
    bot.reply_to(message, list_keys(), parse_mode='Markdown')

print("🤖 Bot jalan...")
bot.polling()
