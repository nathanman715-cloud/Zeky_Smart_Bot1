import telebot
import requests
import json
import time
import os
import random
from flask import Flask
from threading import Thread
from datetime import datetime

# ======================== ቶከን ========================
# ⚠️ አዲስ ቶከን ከ @BotFather አምጥተህ እዚህ ጣል
BOT_TOKEN = "7996870817:AAGuIpYnjo6tMgrpMMhSYgzSnCkPK2iW9Sk"  # ቀይረው!
bot = telebot.TeleBot(BOT_TOKEN)

# ======================== ለማስተናገጃ ========================
app = Flask(__name__)

@app.route('/')
def home():
    return "✅ Zeky AI Bot is Running Perfectly!"

def run_server():
    app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 8080)))

def keep_alive():
    Thread(target=run_server).start()

# ======================== ምስል መሳል ተግባር ========================
def generate_image(prompt):
    """ፈጣን እና ነጻ የሆነ ምስል መፍጠሪያ"""
    try:
        # ሶስት የተለያዩ ነጻ APIs
        apis = [
            f"https://image.pollinations.ai/prompt/{prompt}?width=1024&height=1024&nologo=true",
            f"https://pollinations.ai/p/{prompt}?model=flux&width=1024&height=1024",
            f"https://image.pollinations.ai/prompt/{prompt}?seed={random.randint(1,1000)}"
        ]
        
        # ፈጣኑን ምረጥ
        for api in apis:
            try:
                response = requests.get(api, timeout=10)
                if response.status_code == 200:
                    return api  # ዩአርኤሉን መልስ
            except:
                continue
        return None
    except Exception as e:
        print(f"Image error: {e}")
        return None

# ======================== ፈጣን መልስ ሰጪ AI ========================
def fast_ai_response(user_message):
    """በጣም ፈጣን የሆነ AI ምላሽ (ነጻ)"""
    
    # በተለምዶ የሚጠየቁ ጥያቄዎች
    responses = {
        "ሰላም": "ሰላም! እንደምን ነህ? በምን ልረዳህ? 😊",
        "እንደምን ነህ": "እግዚአብሔር ጥሩ, አመሰግናለሁ! አንተስ?",
        "ስምህ ማን ነው": "ስሜ Zeky AI ነው! በአማርኛ የምመልስ ኃያል ሮቦት ነኝ 🤖",
        "እንዴት ነህ": "ደስ እያለኝ ነው! አንተ እንዴት?",
        "አመሰግናለሁ": "ምንም አይደለም! ሌላ እገዛ እንፈልጋለህ?",
        "ቻው": "ቻው! መልካም ቀን ይሁንልህ! 👋",
        "በህ": "ደህና ሁን! ተመን መጠበቅሃለሁ 👋",
        "ምስል": "ምስል ለመሳል በቀላሉ 'ሳልልኝ ድመት' በል! 🎨",
        "ድምጽ": "የድምጽ መልእክት መላክ ትችላለህ! እሰማለሁ 🎙️",
        "ጤና": "ጤና ይስጥልን! አንተን ጥንቃቄ አድርግ ✨",
        "ፍቅር": "እኔም በአንተ ተጠቃሚዎች ሁሉ እወዳለሁ! ❤️",
    }
    
    # በቀጥታ መልስ ካለ
    for key, value in responses.items():
        if key in user_message:
            return value
    
    # ምስል ለመሳል መጠየቂያ
    if any(w in user_message for w in ["ሳልልኝ", "ሥዕል", "ሳል", "draw"]):
        return "img_req"
    
    # የራሱ AI ምላሽ (ፈጣን እና ቀጥተኛ)
    topics = {
        "ኢትዮጵያ": "ኢትዮጵያ ታላቅ ታሪክ ያላት አፍሪካ ውስጥ ነጻ የወጣች ሀገር ናት! አዲስ አበባ ዋና ከተማዋ ነው።",
        "አማርኛ": "አማርኛ የኢትዮጵያ ብሔራዊ ቋንቋ ሲሆን 120 ሚሊዮን ሰዎች ይናገሩታል!",
        "ፕሮግራሚንግ": "ፕሮግራሚንግ ኮምፒውተርን ማስተዋል ነው! Python, JavaScript በጣም ተወዳጅ ናቸው።",
        "ሮቦት": "እኔ ራሴ AI ሮቦት ነኝ! በማህበረሰብ ላይ ለመርዳት ተፈጥሬያለሁ 🤖"
    }
    
    for key, value in topics.items():
        if key in user_message:
            return value + " ሌላ ምን ማወቅ ትፈልጋለህ?"
    
    # አጠቃላይ መልስ
    return f"አመሰግናለሁ '{user_message}' ስላልከኝ። እኔ Zeky AI ነኝ። ስለ ምን ማወቅ ትፈልጋለህ? ከሆነም 'ሳልልኝ' በል ምስል ልሰራልህ! 🎨"

# ======================== ትዕዛዞች ========================
@bot.message_handler(commands=['start'])
def start_command(message):
    user_name = message.from_user.first_name
    welcome = f"""🎉 እንኳን ደህና መጣህ {user_name}! 🎉

🤖 እኔ **Zeky AI** ነኝ - ኃያል እና ፈጣን የአማርኛ ሮቦት!

✨ **ማድረግ የምችላቸው፦**
├ 🎨 ምስል መሳል - 'ሳልልኝ ድመት' በል
├ 💬 ማንኛውንም ነገር መጠየቅ
├ 🎙️ የድምጽ መልእክት መላክ
├ 📁 ፋይል መላክ
└ ⚡ ፈጣን ምላሽ (ምንም እምቢታ የለም!)

📝 **ምሳሌ**፦
• ሰላም
• ሳልልኝ አንበሳ
• ኢትዮጵያ ምን ታዋቂ ነገር አላት?

🚀 ንግግር ልንጀምር! ምን ትፈልጋለህ?"""
    bot.reply_to(message, welcome)

@bot.message_handler(commands=['help'])
def help_command(message):
    help_text = """📚 **Zeky AI እገዛ**

🎨 **ምስል መሳል፦**
• 'ሳልልኝ ድመት' - የድመት ምስል
• 'ሳልልኝ ኢትዮጵያ' - የኢትዮጵያ ምስል
• 'ሳልልኝ ገጠር' - የገጠር ሥዕል

💬 **ጥያቄዎች፦**
• ስለ ኢትዮጵያ ጠይቀኝ
• ስለ ፕሮግራሚንግ ጠይቀኝ  
• ስለ ታሪክ ጠይቀኝ

🎙️ **ድምጽ፦**
• የድምጽ መልእክት ላክልኝ እሰማለሁ

⚡ **ፈጣን ምላሽ - 24/7 እሰራለሁ!**"""
    bot.reply_to(message, help_text)

# ======================== ዋናው የንግግር ክፍል ========================
@bot.message_handler(func=lambda message: True)
def handle_message(message):
    user_text = message.text.lower() if message.text else ""
    
    # ታይፒንግ አኒሜሽን
    bot.send_chat_action(message.chat.id, 'typing')
    
    # ምስል መሳል
    if any(w in user_text for w in ["ሳልልኝ", "ሳል", "ሥዕል", "ሳልልኝ", "draw", "image"]):
        # ጥያቄውን አውጣ
        prompt = message.text
        for word in ["ሳልልኝ", "ሳል", "ሥዕል", "draw", "image"]:
            prompt = prompt.replace(word, "")
        prompt = prompt.strip()
        
        if not prompt:
            prompt = "beautiful ethiopian landscape art"
        
        bot.send_message(message.chat.id, "🎨 እየሳልሁ ነው... ትንሽ ቆይ!")
        
        img_url = generate_image(prompt)
        if img_url:
            bot.send_photo(message.chat.id, img_url, caption=f"🖼️ '{prompt}' - Zeky AI")
        else:
            bot.send_message(message.chat.id, "😅 ይቅርታ! ምስል መሳል አልቻልኩም። እንደገና ሞክር ወይም አጭር ጽሑፍ ጻፍ።")
        return
    
    # የድምጽ መልእክት
    if message.voice:
        bot.reply_to(message, "🎙️ የድምጽ መልእክትህን ሰማሁ! አሁን ግን ጽሑፍ ብትጽፍ በተሻለ መልስ ልሰጥህ እችላለሁ። በቅርቡ የድምጽ መልስ እጨምራለሁ! 🚀")
        return
    
    # ፋይል ከላከ
    if message.document:
        bot.reply_to(message, "📁 ፋይልህን ተቀበልኩ! ምን እንድሰራለት ትፈልጋለህ?")
        return
    
    # መደበኛ ጽሑፍ ምላሽ
    if message.text:
        response = fast_ai_response(message.text)
        
        if response == "img_req":
            bot.send_message(message.chat.id, "🎨 ምን አይነት ምስል ልሰራልህ? 'ሳልልኝ ድመት' በል!")
        else:
            bot.reply_to(message, response)

# ======================== የስህተት አያያዝ ========================
@bot.message_handler(content_types=['sticker'])
def handle_sticker(message):
    bot.reply_to(message, "🎭 ቆንጆ ስቲከር! አመሰግናለሁ! 😊")

@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    bot.reply_to(message, "📸 ውብ ፎቶ ነው! ስላካፈልከኝ አመሰግናለሁ!")

# ======================== ቦት ማስነሳት ========================
if __name__ == "__main__":
    keep_alive()
    print("🚀 Zeky AI Bot is RUNNING...")
    print("✅ በጣም ፈጣን እና ሙሉ ችሎታ ያለው!")
    bot.infinity_polling(timeout=10, long_polling_timeout=5)
