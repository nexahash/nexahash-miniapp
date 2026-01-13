from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()


@app.get("/", response_class=HTMLResponse)
async def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>NEXAHASH</title>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <script src="https://telegram.org/js/telegram-web-app.js"></script>
    </head>
    <body style="background:#0B0B10;color:white;font-family:Arial;text-align:center;">
        <h1>NEXAHASH</h1>
        <p>Mini App skeleton</p>

        <script>
            const tg = window.Telegram.WebApp;
            tg.ready();
            console.log(tg.initDataUnsafe);
        </script>
    </body>
    </html>
    """
