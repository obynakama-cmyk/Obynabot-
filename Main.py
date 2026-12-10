import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

def keep_alive():
    port = int(os.environ.get("PORT", 10000))
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Bot is running")
        def log_message(self, *args):
            pass
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()

threading.Thread(target=keep_alive, daemon=True).start()
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes, CallbackQueryHandler...

TOKEN = os.getenv("TOKEN")
ADMIN_ID = 6892266126

LIEN_INSCRIPTION = "https://1wlucb.life/casino?p=5roc"
CODE_PROMO = "r1000d"
ROBOT_LINK = "@Luckyfallbot"

utilisateurs_valides = set()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📊 PRÉSENTATION", callback_data="presentation")],
        [InlineKeyboardButton("1️⃣ 📝 INSCRIPTION", callback_data="inscription")],
        [InlineKeyboardButton("2️⃣ 🎁 CODE PROMO : r1000d", callback_data="promo")],
        [InlineKeyboardButton("3️⃣ 🤖 ACCÈS AU ROBOT", callback_data="robot")],
        [InlineKeyboardButton("✅ J'ai créé mon compte", callback_data="jai_cree")],
    ]
    await update.message.reply_text(
        "👋 Bienvenue sur *OBYNABOT* 🔥\n\nSuis les étapes pour débloquer le robot :\n\n1. Inscris-toi avec le lien\n2. Utilise le code promo\n3. Débloque l'accès",
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode="Markdown"
    )

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
        if query.data == "presentation":
        await query.message.reply_text("👋 *PRÉSENTATION OBYNABOT* 🔥\n\nObynabot est un bot Telegram qui aide les utilisateurs à s'inscrire sur 1win et à débloquer l'accès au robot Luckyfall.", parse_mode="Markdown")
        await query.message.reply_text("⚙️ *COMMENT ÇA MARCHE ?*\n\n1️⃣ Tu t'inscris avec le lien\n2️⃣ Tu mets le code promo r1000d\n3️⃣ Tu cliques sur 'J'ai créé mon compte'\n4️⃣ L'admin te valide\n5️⃣ Tu débloques le robot 🤖", parse_mode="Markdown")
        await query.message.reply_text("🎯 *À QUOI ÇA SERT ?*\n\n✅ Guider l'utilisateur étape par étape\n✅ Vérifier que le compte est bien créé\n✅ Donner l'accès au robot seulement aux comptes validés", parse_mode="Markdown")
        return
    user_id = query.from_user.id
    if query.data == "inscription":
        await query.message.reply_text(f"📝 *ÉTAPE 1 : INSCRIPTION*\n\nClique ici 👇\n{LIEN_INSCRIPTION}", parse_mode="Markdown")
    elif query.data == "promo":
        await query.message.reply_text(f"🎁 *ÉTAPE 2 : CODE PROMO*\n\nMets ce code à l'inscription :\n\n`{CODE_PROMO}`", parse_mode="Markdown")
    elif query.data == "robot":
        if user_id in utilisateurs_valides:
            await query.message.reply_text(f"✅ *ACCÈS DÉBLOQUÉ !*\n\nVoici le robot 👇\n{ROBOT_LINK}", parse_mode="Markdown")
        else:
            await query.message.reply_text("🔒 *ACCÈS BLOQUÉ*\n\nCrée d'abord ton compte avec le lien + code promo, puis clique sur « J'ai créé mon compte ».", parse_mode="Markdown")
    elif query.data == "jai_cree":
        await query.message.reply_text("Envoie-moi ton pseudo / ID pour que je vérifie ton compte.")
        context.user_data["attente_pseudo"] = True

async def recevoir_pseudo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if context.user_data.get("attente_pseudo"):
        pseudo = update.message.text
        await context.bot.send_message(chat_id=ADMIN_ID, text=f"🔔 Nouvelle demande\nUser: @{update.message.from_user.username} ({update.message.from_user.id})\nPseudo: {pseudo}\n\nPour valider : /valider {update.message.from_user.id}")
        await update.message.reply_text("✅ Demande envoyée ! Attends ma validation.")
        context.user_data["attente_pseudo"] = False

async def valider(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.from_user.id != ADMIN_ID:
        return
    try:
        id_a_valider = int(context.args[0])
        utilisateurs_valides.add(id_a_valider)
        await context.bot.send_message(chat_id=id_a_valider, text="🎉 Validé ! Clique sur ACCÈS AU ROBOT.")
        await update.message.reply_text("Validé ✅")
    except:
        await update.message.reply_text("Utilise : /valider ID")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("valider", valider))
app.add_handler(CallbackQueryHandler(button))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, recevoir_pseudo))
app.run_polling()
