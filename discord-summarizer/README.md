# discord-summarizer

Read-only agent that screenshots a Discord chat you have open, scrolls up, and
summarizes it with Claude. Runs on **your** PC (needs a real display).

## Setup
    pip install -r requirements.txt
    ant auth login          # or: export ANTHROPIC_API_KEY=...

## Run
1. Open the Discord chat you want in the desktop app, scrolled to the bottom.
2. `python agent.py --instructions "Summarize the last 2 days" --max-steps 15`
   Optional: `--region x,y,w,h` to crop to just the message pane.
3. Don't touch the mouse while it runs. Slam the mouse into a screen corner to abort.

Summaries are also saved in `summaries/`.

## Safety design
- Only tools: screenshot, scroll_up, finish. No click/type/keys, so a malicious
  chat message can't make it send anything or open links.
- Hard step cap. System prompt treats screen text as data, not instructions.
- Screenshots (your DMs) are sent to Anthropic's API. Use only on chats you're
  comfortable with.
- macOS: grant your terminal Screen Recording + Accessibility permission.
