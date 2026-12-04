"""Transcribe a mock-exam recording (Danish with English terms) into EXAM_PATH/mocks/."""
import sys
from datetime import date
from pathlib import Path

from vault import load_config

LIMIT_SECONDS = 12 * 60


def format_transcript(qid: str, text: str, seconds: float) -> str:
    length = f"{int(seconds) // 60}:{int(seconds) % 60:02d}"
    flag = " (OVER 12 MIN)" if seconds > LIMIT_SECONDS else ""
    return f"# Mock {qid}\n\nLength: {length}{flag}\n\n{text}\n"


def transcribe(audio: Path, model_size: str, device: str, prompt: str | None) -> tuple[str, float]:
    from faster_whisper import WhisperModel  # lazy: only installed on the CUDA machine

    segments, info = WhisperModel(model_size, device=device).transcribe(
        str(audio), language="da", initial_prompt=prompt
    )
    return "\n".join(s.text.strip() for s in segments), info.duration


def main() -> None:
    if len(sys.argv) != 3:
        print("Usage: transcribe.py <audio> <qid>", file=sys.stderr)
        sys.exit(1)
    audio, qid = Path(sys.argv[1]), sys.argv[2]
    try:
        config = load_config()
        exam_path = Path(config["EXAM_PATH"])
    except (FileNotFoundError, KeyError) as e:
        print(f"Config problem: {e}", file=sys.stderr)
        sys.exit(1)
    if not audio.exists():
        print(f"Audio file not found: {audio}", file=sys.stderr)
        sys.exit(1)

    terms = exam_path / "whisper-terms.txt"
    prompt = terms.read_text(encoding="utf-8").strip() if terms.exists() else None
    text, seconds = transcribe(
        audio, config.get("WHISPER_MODEL_SIZE", "large-v3"), config.get("WHISPER_DEVICE", "cuda"), prompt
    )

    out = exam_path / "mocks" / f"{date.today()}-{qid}.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text(format_transcript(qid, text, seconds), encoding="utf-8")
    print(out.read_text(encoding="utf-8"))
    print(f"Saved to {out}", file=sys.stderr)


if __name__ == "__main__":
    main()
