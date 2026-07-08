⚙️ 后续配置说明
要让这个工作流运转起来，您需要在 GitHub 仓库的 Settings -> Secrets and variables -> Actions 中添加以下三个 Repository secrets：

APP_URLS:

作用: 您的应用网址。

示例 (单网址): https://my-app.koyeb.app

示例 (多网址): https://my-app.koyeb.app, https://my-other-app.onrender.com

TELEGRAM_BOT_TOKEN: 您从 @BotFather 获取的机器人 Token。

TELEGRAM_CHAT_ID: 接收通知的账号或群组 ID。

💡 贴心提示：通知频率优化
如果您设置为每 15 分钟运行一次，并且每次成功都发送 Telegram 通知，您的手机可能会被消息轰炸。如果您觉得太吵，可以修改 keep.py 中的逻辑，注释掉 response.status_code == 200 时的 send_telegram_notify 调用，这样机器人就只会在您的网站挂掉或无法访问时才报警。
