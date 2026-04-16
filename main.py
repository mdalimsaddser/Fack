import os
import random
import string
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
from faker import Faker

# Initialize fake data generator
fake = Faker()

# Get bot token from environment variable (or hardcode temporarily)
BOT_TOKEN = os.environ.get("BOT_TOKEN", "8015991961:AAHvjZJ8YOc_bpnEmk3l7pmQS8Uw1UwIh94")

def generate_password(length=10):
    """Generate a random password with letters, digits, and special chars."""
    chars = string.ascii_letters + string.digits + "!@#$%"
    return ''.join(random.choice(chars) for _ in range(length))

def generate_verification_code(length=6):
    """Generate a random numeric OTP (simulated)."""
    return ''.join(random.choice(string.digits) for _ in range(length))

async def gen_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /gen command - generate all fake data."""
    # Fake personal info
    first_name = fake.first_name()
    last_name = fake.last_name()
    full_name = f"{first_name} {last_name}"
    company = fake.company()

    # Personal Gmail (always @gmail.com)
    personal_email = f"{first_name.lower()}.{last_name.lower()}{random.randint(10, 999)}@gmail.com"

    # Team email based on company name (remove special chars)
    company_domain = company.lower().replace(" ", "").replace(",", "").replace(".", "")
    company_domain = ''.join(c for c in company_domain if c.isalnum())
    team_email = f"team@{company_domain}.com"

    # Fake credentials
    password = generate_password()
    verification_code = generate_verification_code()

    # Build the message
    message = (
        f" *Fake ID Generator (Test/Spam Simulation)*\n\n"
        f" *Name:* `{full_name}`\n"
        f" *Company:* `{company}`\n"
        f" *Personal Gmail:* `{personal_email}`\n"
        f" *Team Gmail:* `{team_email}`\n"
        f" *Password:* `{password}`\n"
        f" *Verification Code:* `{verification_code}`\n\n"
        f" This data is completely fake. Real verification codes cannot be received here."
    )
    await update.message.reply_text(message, parse_mode="Markdown")

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /start command."""
    await update.message.reply_text(
        " Hello! I generate fake data for testing.\n"
        "Use /gen to get a fake name, company, Gmail, team Gmail, password, and a simulated verification code.\n\n"
        " I cannot receive real emails or actual verification codes from websites."
    )

def main():
    """Start the bot."""
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(CommandHandler("gen", gen_command))
    print(" Bot is running... (Fake data generator)")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
