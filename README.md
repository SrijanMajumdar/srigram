<p align="center">
    <b>Telegram MTProto API Framework for Python</b>
    <br>
    <a href="https://github.com/SrijanMajumdar">
        Homepage
    </a>
    •
    <a href="https://github.com/SrijanMajumdar/srigram/issues">
        Issues
    </a>
    •
    <a href="https://t.me/Srigram">
        Support Chat & News
    </a>
</p>

## Srigram

> Elegant, modern and asynchronous Telegram MTProto API framework in Python for users and bots.

```python
from srigram import Sri, filters

app = Sri(
    "my_bot",
    api_id=1234567,
    api_hash="your_api_hash_here"
    signature="Sri"
)

@app.on_message(filters.private)
async def hello(client, message):
    await message.reply("Hello from Srigram! 🚀")

app.run()
