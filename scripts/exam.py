"""Read-only access to the demo exam questions and the mock log in EXAM_PATH."""
import re
import subprocess
import sys
from pathlib import Path

from vault import load_config

HEADING = re.compile(r"^\s*(0\.\d+)\s+(.+?)\.?\s*$")
PDF_NAME = "demo-question-2025.pdf"


def split_questions(text: str) -> dict[str, tuple[str, str]]:
    """qid -> (area, body). Table-of-contents lines (dot leaders) are skipped."""
    questions: dict[str, tuple[str, str]] = {}
    current = None
    body: list[str] = []
    for line in text.splitlines():
        match = HEADING.match(line)
        if match and ". . ." not in line:
            if current:
                questions[current[0]] = (current[1], "\n".join(body).strip())
            area = match.group(2).strip()
            current = (match.group(1), area[0].upper() + area[1:].lower())
            body = []
        elif current:
            body.append(line)
    if current:
        questions[current[0]] = (current[1], "\n".join(body).strip())
    return questions


def mocked_ids(mocks_dir: Path) -> set[str]:
    """Question ids with a saved transcript (<date>-<qid>.md) in mocks_dir."""
    return {p.stem.rsplit("-", 1)[1] for p in Path(mocks_dir).glob("*-0.*.md")}


def _exam_path() -> Path:
    config = load_config()
    if "EXAM_PATH" not in config:
        raise ValueError("config.env is missing the EXAM_PATH key. See config.example.env.")
    return Path(config["EXAM_PATH"])


def _load_questions(exam_path: Path) -> dict[str, tuple[str, str]]:
    pdf = exam_path / PDF_NAME
    if not pdf.exists():
        raise FileNotFoundError(f"Demo questions not found at {pdf}")
    text = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    return split_questions(text)


def main() -> None:
    usage = "Usage: exam.py questions | exam.py question <qid>"
    try:
        exam_path = _exam_path()
        questions = _load_questions(exam_path)
        if sys.argv[1:] == ["questions"]:
            done = mocked_ids(exam_path / "mocks")
            for qid, (area, _) in questions.items():
                print(f"{qid}\t{area}\t{'mocked' if qid in done else '-'}")
        elif len(sys.argv) == 3 and sys.argv[1] == "question":
            if sys.argv[2] not in questions:
                raise ValueError(f"Unknown question id: {sys.argv[2]}")
            print(questions[sys.argv[2]][1])
        else:
            raise ValueError(usage)
    except (FileNotFoundError, ValueError) as e:
        print(str(e), file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
