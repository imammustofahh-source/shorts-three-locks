"""Write the AI Shorts three-locks formula, applied beat by beat."""

import os
from pathlib import Path

ENTRY = """THE THREE LOCKS FORMULA — rerun it tomorrow on any concept.

LOCK 1, HOOK (0-2s): Open on the result, never the setup. Frame one is the payoff object filling 70% of a 9:16 frame, already changed. First spoken line states the change and withholds the cause: "I slept. My wallet didn't." Plant one open loop with a number in it — a balance, a time, a count — because numbers make viewers wait for the matching number at the end.

LOCK 2, CAPTION: Word-by-word captions, maximum three words on screen, bold sans (Montserrat ExtraBold or CapCut's Bold), white with a 6px black stroke, lower third above the platform UI. Highlight only the loop words — the number, the verb, the surprise noun — in yellow; everything else stays white so the eye lands where the story turns. Captions appear on the spoken beat, never before it.

LOCK 3, RETENTION: Beat map for 30 seconds. 0-2 hook. 2-6 proof the claim is real. 6-18 three escalating receipts, one every four seconds, each ending on a half-finished sentence the next beat completes. 18-24 the one failure, shown not told. 24-30 payoff: the opening number returns, changed, and the last frame matches frame one so the loop replays invisibly. Re-hook at 8s and 18s with a new question the viewer did not know they had.

TOOL CHAIN: Script in any LLM with the beat map pasted in; voice with ElevenLabs (stability 0.45, similarity 0.8, speed 1.05); visuals generated 9:16, seed locked per series; captions auto in CapCut then hand-highlighted; cut on breaths, export 1080x1920, loudness -14 LUFS.

APPLIED — "I Let My AI Farm a Testnet While I Slept": 0-2 phone alarm at 06:00, wallet balance already moved, line: "I slept. My wallet didn't." 2-6 balance close-up, open loop: "Three things happened at 2, 3:30 and 5." 6-18 one line each: 02:00 claimed the faucet, 03:30 staked the drip, 05:00 swapped before the rate moved. 18-24 the failure: one transaction reverted, gas gone, shown on screen. 24-30 balance now, final line answers the hook and opens tomorrow's: "Tonight it farms alone. Tomorrow I check if it learned."

SERIES RULE: Keep the same frame one, caption style and beat lengths every episode; only the number, the receipts and the failure change. Viewers subscribe to the lock, not the topic."""


def output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main():
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
