import asyncio
import random
import string
from aiosmtplib import SMTP, SMTPException

SMTP_TIMEOUT = 10
HELO_DOMAIN = "yourdomain.com"
FROM_ADDRESS = "probe@yourdomain.com"

RETRY_DELAY = 5
MAX_RETRIES = 2


async def smtp_connect(mx_host: str):
    try:
        client = SMTP(hostname=mx_host, port=25, timeout=SMTP_TIMEOUT)
        await client.connect()
        await client.ehlo(HELO_DOMAIN)
        return client
    except Exception:
        return None


# 🔁 Greylist-aware mailbox check
async def check_mailbox_with_retry(mx_host: str, email: str):
    for _ in range(MAX_RETRIES):
        client = await smtp_connect(mx_host)
        if not client:
            return "server_unreachable"

        try:
            await client.mail(FROM_ADDRESS)
            code, _ = await client.rcpt(email)

            if code == 250:
                await client.quit()
                return "valid"

            elif code == 550:
                await client.quit()
                return "invalid"

            elif code in (450, 451, 452):
                await client.quit()
                await asyncio.sleep(RETRY_DELAY)
                continue

            else:
                await client.quit()
                return "unknown"

        except SMTPException:
            await client.quit()
            return "error"

    return "greylisted"


# 🎯 Catch-all detection
def random_email(domain: str) -> str:
    rand = ''.join(random.choices(string.ascii_lowercase + string.digits, k=12))
    return f"{rand}@{domain}"


async def detect_catch_all(mx_host: str, real_email: str):
    domain = real_email.split("@")[1]
    fake_email = random_email(domain)

    client = await smtp_connect(mx_host)
    if not client:
        return None

    try:
        await client.mail(FROM_ADDRESS)
        code_real, _ = await client.rcpt(real_email)
        code_fake, _ = await client.rcpt(fake_email)

        if code_real == 250 and code_fake == 250:
            return True
        return False

    except Exception:
        return None

    finally:
        try:
            await client.quit()
        except:
            pass
