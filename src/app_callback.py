import telebot
import base

bot = telebot.TeleBot(base.TOKEN)
print("bot created....")

@bot.message_handler(commands=["media"])
def show_media_menu(message):
    markup = telebot.types.InlineKeyboardMarkup()
    photo_offline = telebot.types.InlineKeyboardButton(text="offline photo", callback_data="photo_offline")
    photo_online = telebot.types.InlineKeyboardButton(text="online photo", callback_data="photo_online")

    video_offline = telebot.types.InlineKeyboardButton(text="offline video", callback_data="video_offline")
    video_online = telebot.types.InlineKeyboardButton(text="online video", callback_data="video_online")  

    document_offline = telebot.types.InlineKeyboardButton(text="offline document", callback_data="document_offline")

    markup.add(photo_offline, photo_online, video_offline, video_online, document_offline)
    bot.send_message(message.chat.id, text="Chosse one of the option", reply_markup=markup)

@bot.callback_query_handler(func= lambda call : True)
def show_media(call):
    call_id = call.message.chat.id

    if call.data == "photo_online":
        bot.send_photo(call_id, photo="https://picsum.photos/600/400", caption="photo online ")

    if call.data == "video_online":
            bot.send_video(call_id, video="https://sample-videos.com/video123/mp4/720/big_buck_bunny_720p_1mb.mp4", caption="video online ")

    if call.data == "photo_offline":
        with open("media/photo_angel.jpg", "rb") as photo_local:

            bot.send_photo(call_id, photo=photo_local , caption="photo offline ")

    if call.data == "document_offline":
        with open("media/ravan.pdf", "rb") as file_local:
    
            bot.send_document(call_id, document=file_local , caption="file offline ")



if __name__ == "__main__":
    bot.infinity_polling()  