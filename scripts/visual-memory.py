"""ClaudeBoss visual feedback memory. Python standard library only."""

import argparse
import datetime as dt
import json
import os
import re
import sys
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DB = ROOT / "memory" / "lessons.jsonl"
DOMAINS = ("animation", "vfx", "modeling", "camera", "audio", "movement", "combat", "ui", "workflow")
VERDICTS = ("approved", "rejected", "needs-work", "preference")
REQUIRED = ("id", "created_at", "project", "domain", "subject", "verdict", "feedback", "lesson", "source")


def read_records(db):
    if not db.exists():
        return []
    records, ids = [], set()
    with db.open(encoding="utf-8") as stream:
        for line_no, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                item = json.loads(line)
                if not isinstance(item, dict) or any(not isinstance(item.get(k), str) or not item[k].strip() for k in REQUIRED):
                    raise ValueError("missing or empty required string field")
                if item["domain"] not in DOMAINS or item["verdict"] not in VERDICTS:
                    raise ValueError("unknown domain or verdict")
                dt.datetime.fromisoformat(item["created_at"].replace("Z", "+00:00"))
                if item["id"] in ids:
                    raise ValueError("duplicate id")
            except (json.JSONDecodeError, ValueError, TypeError) as exc:
                raise ValueError(f"{db}:{line_no}: {exc}") from exc
            ids.add(item["id"])
            records.append(item)
    return records


def show(item):
    print(f"[{item['verdict']}] {item['project']} / {item['domain']} / {item['subject']} ({item['id']})")
    print(f"  Feedback: {item['feedback']}")
    print(f"  Aplicar: {item['lesson']}")
    print(f"  Fonte: {item['source']}")
    if item.get("evidence"):
        print(f"  Evidência: {item['evidence']}")


def main():
    parser = argparse.ArgumentParser(description="Memória visual do ClaudeBoss")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB, help="JSONL alternativo para teste")
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add", help="registrar feedback e lição, sem promover automaticamente")
    add.add_argument("--project", required=True)
    add.add_argument("--domain", choices=DOMAINS, required=True)
    add.add_argument("--subject", required=True)
    add.add_argument("--verdict", choices=VERDICTS, required=True)
    add.add_argument("--feedback", required=True)
    add.add_argument("--lesson", required=True)
    add.add_argument("--source", required=True, help="origem do feedback; usuário, teste ou referência")
    add.add_argument("--evidence", default="", help="caminho ou URL de gravação/print")
    find = sub.add_parser("search", help="buscar projeto específico e lições globais")
    find.add_argument("--project", required=True)
    find.add_argument("--domain", choices=DOMAINS)
    find.add_argument("--query", default="")
    find.add_argument("--limit", type=int, default=12)
    sub.add_parser("validate", help="validar o arquivo inteiro")
    args = parser.parse_args()
    try:
        records = read_records(args.db)
        if args.command == "add":
            for field in ("project", "subject", "feedback", "lesson", "source"):
                if not getattr(args, field).strip():
                    parser.error(f"--{field} cannot be blank")
            item = {"id": uuid.uuid4().hex[:12], "created_at": dt.datetime.now(dt.timezone.utc).isoformat(),
                    "project": args.project.strip(), "domain": args.domain, "subject": args.subject.strip(),
                    "verdict": args.verdict, "feedback": args.feedback.strip(), "lesson": args.lesson.strip(),
                    "source": args.source.strip(), "evidence": args.evidence.strip()}
            args.db.parent.mkdir(parents=True, exist_ok=True)
            with args.db.open("a", encoding="utf-8", newline="\n") as stream:
                stream.write(json.dumps(item, ensure_ascii=False) + "\n")
                stream.flush()
                os.fsync(stream.fileno())
            show(item)
        elif args.command == "validate":
            print(f"OK: {len(records)} registros válidos")
        else:
            if args.limit < 1:
                parser.error("--limit must be positive")
            qwords = set(re.findall(r"\w+", args.query.casefold()))
            matches = []
            for item in records:
                if item["project"].casefold() not in (args.project.casefold(), "global"):
                    continue
                if args.domain and item["domain"] != args.domain:
                    continue
                haystack = " ".join(str(item.get(k, "")) for k in ("subject", "feedback", "lesson", "domain")).casefold()
                score = sum(word in haystack for word in qwords)
                if qwords and not score:
                    continue
                matches.append((score, item["project"].casefold() == args.project.casefold(), item["created_at"], item))
            matches.sort(key=lambda row: (row[0], row[1], row[2]), reverse=True)
            for _, _, _, item in matches[:args.limit]:
                show(item)
            print(f"{min(len(matches), args.limit)} de {len(matches)} resultados")
    except (OSError, ValueError) as exc:
        print(f"Erro: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
