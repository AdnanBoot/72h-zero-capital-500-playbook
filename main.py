import os
from pathlib import Path

PLAYBOOK = """72-Hour $500 Playbook ($0 Capital | AI Assistant, Vercel, Gmail, Stripe)

Offer: 24h dental landing page (booking form, gallery, map) for $250, paid when live. 2 clients = $500.

H0-8 (Demo): Prompt AI assistant to build a 1-page dental demo (booking form, before/after gallery). Host free on Vercel.

H8-24 (Outreach): On Google Maps, find 50 local dental clinics with no site or a broken site (pain: losing mobile patients). Email via Gmail:
"Subject: Booking page demo for [Clinic]
Hi [Name], [Clinic] on Google Maps lacks a mobile booking page, costing patients. Preview I built: [Vercel URL]. I'll customize and launch it on your domain in 24h for $250—pay via Stripe only once live. Reply YES."

H24-48 (Client 1, $250): First YES -> customize with AI, deploy to their domain on Vercel, send Stripe link, collect $250.

H48-72 (Client 2, $250): Follow up the other 49 clinics on Gmail ("Still want your 24h booking page?"); close #2, deploy, collect $250 via Stripe. Total: $500."""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(PLAYBOOK.strip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
