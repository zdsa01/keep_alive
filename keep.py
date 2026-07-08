import os
import requests
import logging

# 配置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s [%(levelname)s] %(message)s')

def send_telegram_notify(status, message):
    """发送 Telegram 通知"""
    bot_token = os.environ.get("TELEGRAM_BOT_TOKEN")
    chat_id = os.environ.get("TELEGRAM_CHAT_ID")
    
    if not bot_token or not chat_id:
        logging.info("🔕 未配置 Telegram Token 或 Chat ID，跳过发送通知。")
        return

    text = f"{status}\n<b>详情:</b>\n{message}"
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": text,
        "parse_mode": "HTML",
        "disable_web_page_preview": True
    }
    
    try:
        requests.post(url, json=payload, timeout=10)
        logging.info("📩 Telegram 通知发送成功")
    except Exception as e:
        logging.error(f"⚠️ Telegram 通知发送失败: {e}")

def keep_alive():
    # 兼容 APP_URLS (多网址) 或 APP_URL (单网址)
    urls_env = os.environ.get("APP_URLS") or os.environ.get("APP_URL")
    
    if not urls_env:
        logging.error("❌ 未配置 APP_URLS 环境变量")
        return

    # 按逗号分割网址，清理空格
    urls = [url.strip() for url in urls_env.split(',') if url.strip()]
    logging.info(f"🔍 检测到 {len(urls)} 个目标地址待处理...")

    for app_url in urls:
        logging.info(f"🌐 正在向目标发送请求: {app_url}")
        try:
            # 发送 GET 请求，超时时间60s以应对冷启动
            response = requests.get(app_url, timeout=60)
            logging.info(f"✅ 请求完成，状态码: {response.status_code}")
            
            if response.status_code == 200:
                send_telegram_notify("✅ <b>服务访问成功</b>", f"<code>{app_url}</code>\n状态码: 200\n🚀放心使用✅")
            else:
                send_telegram_notify("⚠️ <b>服务状态异常</b>", f"<code>{app_url}</code>\n状态码: {response.status_code}\n⚠️赶快重新部署❌")
                
        except requests.exceptions.RequestException as e:
            error_msg = str(e)
            logging.error(f"❌ 网络访问失败: {error_msg}")
            send_telegram_notify("❌ <b>服务访问失败</b>", f"<code>{app_url}</code>\n错误: {error_msg}")

if __name__ == "__main__":
    keep_alive()
