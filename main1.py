import os
import json
import logging
import asyncio
import re
from pyrogram import Client, filters
from pyrogram.types import ChatPermissions
from pyrogram.enums import ParseMode, ChatMemberStatus, ChatType

# ----- LOGGING -----
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
    handlers=[
        logging.FileHandler("group_bot.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# ----- CONFIG LOAD -----
CONFIG_FILE = "config.json"
default_config = {
    "api_id": "YOUR_API_ID",
    "api_hash": "YOUR_API_HASH",
    "group_settings": {
        "title": "My Auto Group",
        "description": "This group was created automatically.",
        "photo_path": "group_photo.jpg",
        "qr_photo_path": "qp.png"
    }
}

if not os.path.exists(CONFIG_FILE):
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(default_config, f, indent=4)
    logger.info(f"Default config created. Please edit {CONFIG_FILE} and restart.")
    exit()

with open(CONFIG_FILE, "r", encoding="utf-8") as f:
    config = json.load(f)

API_ID = config["api_id"]
API_HASH = config["api_hash"]
GROUP_TITLE = config["group_settings"]["title"]
GROUP_DESCRIPTION = config["group_settings"]["description"]
GROUP_PHOTO_PATH = config["group_settings"]["photo_path"]
QR_PHOTO_PATH = config["group_settings"].get("qr_photo_path", "qp.jpeg")

# ----- BOT CLIENT -----
app = Client("windows_auto_group_bot", api_id=API_ID, api_hash=API_HASH)

# ----- PHOTO VALIDATION -----
def is_valid_photo(path):
    if not path or not os.path.isfile(path):
        logger.error(f"Photo path '{path}' does not exist.")
        return False
    ext = os.path.splitext(path)[1].lower()
    if ext not in [".jpg", ".jpeg", ".png"]:
        logger.error("Photo file must be JPG or PNG format.")
        return False
    if os.path.getsize(path) > 10 * 1024 * 1024:
        logger.error("Photo file exceeds 10MB size limit.")
        return False
    return True

# ----- MAIN HANDLER -----
@app.on_message(filters.outgoing & filters.text)
async def handle_trigger(client, message):
    text = message.text.strip()

    if text == ".bin":
        await client.send_message(message.chat.id, "Binance id : `Not Available`", parse_mode=ParseMode.MARKDOWN)
        await client.delete_messages(message.chat.id, message.id)
        return

    if text == ".upi":
        await client.send_message(message.chat.id, "Upi id : `Not Available`", parse_mode=ParseMode.MARKDOWN)
        await client.delete_messages(message.chat.id, message.id)
        return

    if text == ".bep":
        await client.send_message(message.chat.id, "Usdt bep20 : `0x8b701117aCA31D622d9D7DB4D8629Ec434f0948A`", parse_mode=ParseMode.MARKDOWN)
        await client.delete_messages(message.chat.id, message.id)
        return

    if text == ".ltc":
        await client.send_message(message.chat.id, "Ltc : `ltc1qhzd7m49yzy7sykujn7jf09se9ys5ynrh06kc7p`", parse_mode=ParseMode.MARKDOWN)
        await client.delete_messages(message.chat.id, message.id)
        return

    if text == ".btc":
        await client.send_message(message.chat.id, "Btc : `bc1qdxrehp8z2uag4esfczzlmeywph5kqt5cx0wgxz`", parse_mode=ParseMode.MARKDOWN)
        await client.delete_messages(message.chat.id, message.id)
        return

    if text == ".erc":
        await client.send_message(message.chat.id, "Usdt Erc20 : `0x8b701117aCA31D622d9D7DB4D8629Ec434f0948A`", parse_mode=ParseMode.MARKDOWN)
        await client.delete_messages(message.chat.id, message.id)
        return

    if text == ".trc":
        await client.send_message(message.chat.id, "Usdt Trc20 : `TH88qh6pnj435vyAoFRiyJnSYsr1A2TkDa`", parse_mode=ParseMode.MARKDOWN)
        await client.delete_messages(message.chat.id, message.id)
        return

    if text == ".sol":
        await client.send_message(message.chat.id, "Sol : `GzeC7UyzyxSSHkow8YTfpM3nsdkCTVPRCFpF5fW8RWxv`", parse_mode=ParseMode.MARKDOWN)
        await client.delete_messages(message.chat.id, message.id)
        return

    # --- .rcv command with fix ---
    if text.startswith(".rcv"):
        arg = text[4:].strip()
        if arg:
            match = re.match(r'^([\d,.]+)\s*(\S.*)?$', arg)
            if match:
                amount = match.group(1).strip()
                currency = match.group(2).strip() if match.group(2) else ""
                holding = f"{amount}{currency}".strip()
                response = f"Received, Holding {holding}, continue deals in your dm"
                sent_message = await client.send_message(message.chat.id, response)
                if message.chat.type in [ChatType.GROUP, ChatType.SUPERGROUP]:
                    try:
                        await client.pin_chat_message(message.chat.id, sent_message.id, disable_notification=True)
                    except Exception as e:
                        logger.error(f"Failed to pin message in chat {message.chat.id}: {e}")
            else:
                await client.send_message(message.chat.id, "❌ Invalid format. Use like `.rcv 20$` or `.rcv 30inr`.")
        else:
            await client.send_message(message.chat.id, "❌ Please enter amount with currency after `.rcv`")
        await client.delete_messages(message.chat.id, message.id)
        return

    if text == ".help":
        help_text = (
            "Available Commands:\n"
            ".bin, .upi, .bep, .ltc, .btc, .erc, .trc20, .sol\n"
            ".rcv <amount+currency> - Confirm received amount\n"
            ".vmm - Show vouch format\n"
            ".mm - Create supergroup\n"
            ".pay - Show payment details\n"
            ".chk <number> - Check mobile info\n"
            ".qr - Show QR code\n"
            ".close - Close chat\n"
            ".block - Block user\n"
            ".clear - Clear chat messages"
        )
        await client.send_message(message.chat.id, help_text)
        await client.delete_messages(message.chat.id, message.id)
        return

    if text == ".vmm":
        try:
            msg = (
                "Thanks for dealing with me\n\n"
                "Please leave a vouch\n\n"
                "Format - `Vouch @nostrus MMd xx$`"
            )
            await client.send_message(message.chat.id, msg)
            logger.info(f"Sent updated vmm message to chat {message.chat.id}")
        except Exception as e:
            logger.error(f"Error sending updated vmm message: {e}")
        await client.delete_messages(message.chat.id, message.id)
        return


    if text == ".mm":
        try:
            logger.info("Creating supergroup...")
            group = await client.create_supergroup(GROUP_TITLE)
            logger.info(f"Group created: ID={group.id}")
            await asyncio.sleep(1)
            try:
                await client.set_chat_description(group.id, GROUP_DESCRIPTION)
                logger.info("Group description set successfully")
            except Exception as e:
                logger.warning(f"Failed to set description: {e}")

            if GROUP_PHOTO_PATH and is_valid_photo(GROUP_PHOTO_PATH):
                try:
                    await client.set_chat_photo(chat_id=group.id, photo=GROUP_PHOTO_PATH)
                    logger.info("Group photo set successfully")
                except Exception as e:
                    logger.error(f"Failed to set group photo: {e}")
            else:
                logger.info("No valid photo file found, skipping photo setup")

            invite_link = None
            try:
                invite_link = await client.export_chat_invite_link(group.id)
                logger.info(f"Invite link generated: {invite_link}")
            except Exception as e:
                logger.error(f"Failed to generate invite link: {e}")

            if invite_link:
                await client.send_message(message.chat.id, f"Join MM Group, Link: {invite_link}")
            else:
                await client.send_message(message.chat.id, "⚠️ Could not generate join link.")

            deal_message = (
                "Hey, could you please state the details of your deal?\n\n"
                "• What exactly is the deal about?\n"
                "• Who's the buyer and who's the seller?\n"
                "• What's the amount of the deal, and in which crypto\n"
                "• Any other important details?"
            )
            await client.send_message(group.id, deal_message)
        except Exception as e:
            logger.error(f"Error in .mm handler: {e}")
            await client.send_message(message.chat.id, "❌ Failed to create group. Check logs for details.")
        await client.delete_messages(message.chat.id, message.id)
        return

    if text == ".pay":
        try:
            pay_message = (
                "💳 Payment Details:\n\n"
                f"Binance id - `Not Available`\n\n"
                f"UPI - `Not Available`\n\n"
                f"USDT TRC20 - `TH88qh6pnj435vyAoFRiyJnSYsr1A2TkDa`\n\n"
                f"USDT ERC20 - `0x8b701117aCA31D622d9D7DB4D8629Ec434f0948A`\n\n"
                f"USDT BEP20 - `0x8b701117aCA31D622d9D7DB4D8629Ec434f0948A`"
            )
            await client.send_message(message.chat.id, pay_message, parse_mode=ParseMode.MARKDOWN)
            logger.info(f"Sent payment details to chat {message.chat.id}")
        except Exception as e:
            logger.error(f"Error sending payment details: {e}")
        await client.delete_messages(message.chat.id, message.id)
        return

    if text.startswith(".chk"):
        number = text[4:].strip()
        if not number.isdigit():
            await client.send_message(message.chat.id, "❌ Please enter a valid number after `.chk`")
            await client.delete_messages(message.chat.id, message.id)
            return

        from playwright.async_api import async_playwright
        url = f"https://restless-feather-4eb3.factotask.workers.dev/phone-lookup?num={number}"
        try:
            async with async_playwright() as p:
                browser = await p.chromium.launch(headless=True)
                page = await browser.new_page()
                await page.goto(url, wait_until="networkidle")
                raw_data = await page.inner_text("body")
                await browser.close()
                logger.info(f"Raw server response: {raw_data}")
                try:
                    json_data = json.loads(raw_data)
                except json.JSONDecodeError:
                    await client.send_message(message.chat.id, "❌ Could not parse server response as JSON.")
                    await client.delete_messages(message.chat.id, message.id)
                    return

                if isinstance(json_data, dict) and json_data.get("message") == "No records found":
                    await client.send_message(message.chat.id, "No Records")
                    await client.delete_messages(message.chat.id, message.id)
                    return

                if isinstance(json_data, list):
                    for record in json_data:
                        msg = (
                            "====\n"
                            "📱 MOBILE INFORMATION\n"
                            "====\n"
                            f"ID: {record.get('id','')}\n"
                            f"👤Name: {record.get('name','')}\n"
                            f"👥Father's Name: {record.get('father_name','')}\n"
                            f"📱Mobile: {record.get('mobile','')}\n"
                            f"👉Alternate Mobile: {record.get('alt_mobile','')}\n"
                            f"🦥Circle: {record.get('circle','')}\n"
                            f"✍️ID Number: {record.get('id_number','')}\n"
                            f"📩Email: {record.get('email','')}\n"
                            f"🏫Address: {record.get('address','')}\n"
                            "========\n"
                            "by @dedplugger"
                        )
                        await client.send_message(message.chat.id, msg)
                    await client.delete_messages(message.chat.id, message.id)
                    return

                await client.send_message(message.chat.id, "⚠️ Unexpected response format.")
        except Exception as e:
            logger.error(f"Error in .chk handler: {e}")
            await client.send_message(message.chat.id, "❌ Failed to fetch number details.")
        await client.delete_messages(message.chat.id, message.id)
        return

    if text == ".qr":
        try:
            if os.path.exists(QR_PHOTO_PATH):
                await client.send_photo(message.chat.id, QR_PHOTO_PATH, caption="Pay and send Screenshot ✅")
                logger.info(f"Sent {QR_PHOTO_PATH} to chat {message.chat.id}")
            else:
                await client.send_message(message.chat.id, f"❌ File not found: {QR_PHOTO_PATH}")
                logger.warning(f"{QR_PHOTO_PATH} not found.")
        except Exception as e:
            logger.error(f"Error sending QR image: {e}")
            await client.send_message(message.chat.id, "❌ Failed to send QR image.")
        await client.delete_messages(message.chat.id, message.id)
        return

    if text == ".close":
        try:
            await client.set_chat_permissions(
                chat_id=message.chat.id,
                permissions=ChatPermissions(can_send_messages=False)
            )
            logger.info(f"Chat {message.chat.id} has been closed - text messages disabled")
        except Exception as e:
            logger.error(f"Error closing chat {message.chat.id}: {e}")
            await client.send_message(
                message.chat.id,
                "❌ Failed to close chat. Make sure I have admin rights with 'Restrict Members' permission."
            )
        await client.delete_messages(message.chat.id, message.id)
        return

    if text == ".block":
        try:
            logger.info(f"Block command used in chat type: {message.chat.type}")
            if message.chat.type not in [ChatType.PRIVATE]:
                await client.send_message(message.chat.id, "❌ This command can only be used in a private chat (DM).")
                await client.delete_messages(message.chat.id, message.id)
                return
            await client.block_user(message.chat.id)
            logger.info(f"Successfully blocked user {message.chat.id}")
            await client.send_message(message.chat.id, "🚫 User has been blocked.")
        except Exception as e:
            logger.error(f"Error blocking user {message.chat.id}: {e}")
            await client.send_message(message.chat.id, f"❌ Failed to block user: {str(e)}")
        await client.delete_messages(message.chat.id, message.id)
        return

    if text == ".clear":
        try:
            count = 0
            me = await client.get_me()
            can_delete_others = False
            import time
            logger.info(f"Clear command used in chat type: {message.chat.type}")
            if message.chat.type == ChatType.PRIVATE:
                try:
                    await client.delete_user_history(message.chat.id)
                    await client.send_message(message.chat.id, "🧹 Chat history cleared for everyone.")
                    logger.info(f"Cleared user history with {message.chat.id}")
                    await client.delete_messages(message.chat.id, message.id)
                    return
                except Exception as e:
                    logger.warning(f"Could not delete user history: {e}")
            elif message.chat.type in [ChatType.GROUP, ChatType.SUPERGROUP]:
                try:
                    member = await client.get_chat_member(message.chat.id, me.id)
                    logger.info(f"Member status: {member.status}")
                    if member.status in [ChatMemberStatus.ADMINISTRATOR, ChatMemberStatus.OWNER]:
                        can_delete_others = getattr(member, "can_delete_messages", True)
                    if member.status == ChatMemberStatus.OWNER:
                        can_delete_others = True
                    logger.info(f"Can delete others: {can_delete_others}")
                except Exception as e:
                    logger.error(f"Error checking member status: {e}")
                    can_delete_others = False
                current_time = time.time()
                deleted_own = 0
                deleted_others = 0
                async for msg in client.get_chat_history(message.chat.id, limit=3000):
                    should_delete = False
                    is_own_message = msg.from_user and msg.from_user.id == me.id
                    if is_own_message:
                        should_delete = True
                    elif can_delete_others:
                        if message.chat.type in [ChatType.GROUP, ChatType.SUPERGROUP]:
                            if msg.date and (current_time - msg.date.timestamp()) < (48 * 3600):
                                should_delete = True
                        elif message.chat.type == ChatType.PRIVATE:
                            should_delete = True
                    if should_delete:
                        try:
                            await client.delete_messages(message.chat.id, msg.id)
                            if is_own_message:
                                deleted_own += 1
                            else:
                                deleted_others += 1
                            count += 1
                            if count % 10 == 0:
                                await asyncio.sleep(0.5)
                            else:
                                await asyncio.sleep(0.1)
                        except Exception as e:
                            logger.debug(f"Could not delete message {msg.id}: {e}")
                            pass
                if message.chat.type == ChatType.PRIVATE:
                    response = f"🧹 Deleted {count} messages from chat."
                elif can_delete_others and deleted_others > 0:
                    response = f"🧹 Deleted {count} total messages ({deleted_own} yours, {deleted_others} others)."
                elif deleted_own > 0:
                    response = f"🧹 Deleted {deleted_own} of your own messages."
                else:
                    response = "❌ No messages could be deleted. Check permissions or message age."
                await client.send_message(message.chat.id, response)
                logger.info(f"Deletion summary for chat {message.chat.id}: {deleted_own} own, {deleted_others} others")
        except Exception as e:
            logger.error(f"Error clearing chat {message.chat.id}: {e}")
            await client.send_message(message.chat.id, f"❌ Failed to clear chat: {str(e)}")
        await client.delete_messages(message.chat.id, message.id)
        return

if __name__ == "__main__":
    logger.info("🚀 Bot started. Commands: .vmm, .mm, .pay, .chk, .qr, .close, .block, .clear, .bin, .upi, .bep, .ltc, .btc, .erc, .trc, .sol, .rcv, .help")
    app.run()
