import json
from collections import defaultdict
from typing import Any, Dict, List, Tuple
import re

PATH = "result_data.json"  # поменяй на свой файл

def extract_text(text) -> str:
    if not text:
        return ""

    # обычная строка
    if isinstance(text, str):
        return text

    # список (как в Telegram)
    if isinstance(text, list):
        parts = []
        for item in text:
            if isinstance(item, str):
                parts.append(item)
            elif isinstance(item, type(dict)):
                # Telegram почти всегда кладёт текст сюда
                parts.append(item.get("text", ""))
        return "".join(parts)

    # на всякий случай
    return str(text)

with open(PATH, "r", encoding="utf-8") as f:
    data = json.load(f)
list_of_dicts = []
petr_messages_count = 0
for mess in data["messages"]:
    if mess.get("from") == "Пётр":
        petr_messages_count += 1
        list_of_dicts.append(mess)
print(petr_messages_count)
# messages = data["chats"]["list"] if isinstance(data, dict) else data
# messages_natasha = data["chats"]["list"] if isinstance(data, dict) else data
# petr_massages_count = 0
# petr_images_count = 0
# petr_stickers_count = 0
# natalia_messages_count = 0
# natalia_stickers_count = 0
# natalia_images_count = 0
# petr_blyazdez_count = 0
# natalia_blyazdez_count = 0
# # pattern = re.compile(r"\b(бля|пиздец)\b", re.IGNORECASE)
# for i in messages_natasha:
#     if i.get("id") == 165648164:
#         messages_in_chat = i["messages"]
#         for message in messages_in_chat:
#             if message.get("from") == "Наталия":
#                 natalia_messages_count += 1
#                 stiker = message.get("file_name") == 'sticker.webp'
#                 if stiker:
#                     natalia_stickers_count += 1
#                 # message_text = extract_text(message.get("text"))
#                 # for blyazdez in pattern.finditer(message_text):
#                 #     natalia_blyazdez_count += 1
#             if message.get("from") == "Пётр":
#                 petr_massages_count += 1
#                 stiker = message.get("file_name") == 'sticker.webp'
#                 if stiker:
#                     petr_stickers_count += 1
#                 # message_text = extract_text(message.get("text"))
#                 # for blyazdez in pattern.finditer(message_text):
#                 #     petr_blyazdez_count += 1

# print("")
# # пример "словарь словарей":
# # stats[user]["messages"] = кол-во сообщений
# # stats[user]["words"]    = кол-во слов
# # stats[user]["chars"]    = кол-во символов
# stats: Dict[str, Dict[str, int]] = defaultdict(lambda: {"messages": 0, "words": 0, "chars": 0})
#
# for msg in messages:
#     if not isinstance(msg, Dict):
#         continue
#     if msg.get("type") != "message":
#         continue
#
#     user = msg.get("from") or msg.get("from_id") or "UNKNOWN"
#     text = extract_text(msg.get("text"))
#
#     if not text.strip():
#         continue
#
#     stats[user]["messages"] += 1
#     stats[user]["words"] += len(text.split())
#     stats[user]["chars"] += len(text)
#
# # превратим обратно в обычный dict (не defaultdict), чтобы красиво печатать/сохранять
# stats = dict(stats)
#
# # топ-10 по словам
# top10 = sorted(stats.items(), key=lambda kv: kv[1]["words"], reverse=True)[:10]
# for user, s in top10:
#     print(f"{user}: words={s['words']}, messages={s['messages']}, chars={s['chars']}")
#
# # если надо сохранить результат
# with open("stats_by_user.json", "w", encoding="utf-8") as f:
#     json.dump(stats, f, ensure_ascii=False, indent=2)
