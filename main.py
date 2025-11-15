import webview
import threading
import time
window = None

def on_window_ready():
    """Вызывается после запуска окна"""
    loading_html = """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <style>
            body {
                margin: 0; padding: 0;
                background: #0f0f1b;
                display: flex; justify-content: center; align-items: center;
                height: 100vh; color: #00ffcc; font-family: Arial, sans-serif;
            }
            .spinner {
                width: 50px; height: 50px;
                border: 4px solid rgba(0, 255, 204, 0.3);
                border-top: 4px solid #00ffcc;
                border-radius: 50%;
                animation: spin 1s linear infinite;
            }
            @keyframes spin { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }
            .text { margin-top: 20px; font-size: 18px; }
        </style>
    </head>
    <body>
        <div><div class="spinner"></div><div class="text">Загрузка CodeQuest...</div></div>
    </body>
    </html>
    """
    window.load_html(loading_html)

    def load_target_site():
        time.sleep(1.5)
        window.load_url("https://rutube.ru/")

    threading.Thread(target=load_target_site, daemon=True).start()

if __name__ == "__main__":
    window = webview.create_window(
        "Шаблон",
        width=1280,
        height=720,
        resizable=True,
        min_size=(800, 600),
        on_top=False
    )
    webview.start(func=on_window_ready)