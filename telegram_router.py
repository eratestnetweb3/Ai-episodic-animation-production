"""Telegram -> GitHub Actions router scaffold.

This file is intentionally API-only: it does not automate Muse login or store
browser cookies. Add credentials through environment secrets on the server.
"""
from __future__ import annotations

import json
import os
import re
import secrets
from pathlib import Path

import httpx
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters

ROOT = Path(__file__).parent
WORKERS = json.loads((ROOT / "config" / "workers.json").read_text())
TAG = re.compile(r"@([A-Za-z0-9_]{3,64})")
BOT_TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
ALLOWED_CHAT_ID = os.environ["ALLOWED_CHAT_ID"]
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN", "")
GITHUB_REPOSITORY = os.environ.get("GITHUB_REPOSITORY", "eratestnetweb3/Ai-episodic-animation-production")
GITHUB_EVENT = os.environ.get("GITHUB_EVENT", "ai-command")
DRY_RUN = os.environ.get("DRY_RUN", "true").lower() != "false"


def approved(text: str) -> bool:
    return bool(re.search(r"\b(approved|approve|disetujui|setujui)\b", text, re.I))


def looks_consequential(text: str) -> bool:
    return bool(re.search(r"\b(render|generate video|produksi video|publish|upload|hapus|delete)\b", text, re.I))


def parse(text: str):
    match = TAG.search(text)
    if not match:
        return None, text.strip()
    alias = match.group(1).lower()
    command = (text[:match.start()] + text[match.end():]).strip()
    return alias, command


async def dispatch(alias: str, command: str, job_id: str, chat_id: str) -> str:
    payload = {"alias": alias, "command": command, "job_id": job_id, "telegram_chat_id": chat_id}
    if DRY_RUN:
        return f"DRY_RUN: job {job_id} siap diarahkan ke @{alias}."
    if not GITHUB_TOKEN:
        return "GITHUB_TOKEN belum dikonfigurasi di server."
    url = f"https://api.github.com/repos/{GITHUB_REPOSITORY}/dispatches"
    headers = {"Authorization": f"Bearer {GITHUB_TOKEN}", "Accept": "application/vnd.github+json"}
    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.post(url, headers=headers, json={"event_type": GITHUB_EVENT, "client_payload": payload})
    if response.status_code != 204:
        return f"GitHub dispatch gagal: HTTP {response.status_code} {response.text[:300]}"
    return f"GitHub Actions menerima job {job_id}."


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if str(update.effective_chat.id) != ALLOWED_CHAT_ID:
        return
    await update.message.reply_text("Router aktif. Alias: " + ", ".join("@" + x for x in WORKERS))


async def on_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or str(update.effective_chat.id) != ALLOWED_CHAT_ID:
        return
    alias, command = parse(update.message.text)
    if not alias:
        await update.message.reply_text("Gunakan tag, contoh: @muse_storyboard buat storyboard Episode 1")
        return
    if alias not in WORKERS:
        await update.message.reply_text(f"Alias @{alias} belum terdaftar.")
        return
    if not command:
        await update.message.reply_text("Perintah setelah tag kosong.")
        return
    if looks_consequential(command) and not approved(command):
        await update.message.reply_text("Aksi ditahan. Tambahkan APPROVED/SETUJUI secara eksplisit.")
        return
    job_id = secrets.token_urlsafe(8)
    result = await dispatch(alias, command, job_id, str(update.effective_chat.id))
    await update.message.reply_text(f"[{job_id}] @{alias}: {result}")


def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, on_text))
    app.run_polling()


if __name__ == "__main__":
    main()
