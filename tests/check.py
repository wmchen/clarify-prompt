"""Validate the portable skill and its Codex interface. Requires PyYAML."""
from pathlib import Path
import re
import yaml

skill = Path(__file__).resolve().parents[1] / "skills" / "clarify-prompt"
source = (skill / "SKILL.md").read_text(encoding="utf-8")
match = re.fullmatch(r"---\n(.*?)\n---\n(.+)", source, re.S)
if not match or not match[2].strip():
    raise SystemExit("Expected YAML frontmatter and instructions in SKILL.md")
meta = yaml.safe_load(match[1])
ui = yaml.safe_load((skill / "agents/openai.yaml").read_text(encoding="utf-8"))["interface"]
for obj, keys in [(meta, ("name", "description")),
                  (ui, ("display_name", "short_description", "default_prompt"))]:
    for key in keys:
        if not isinstance(obj.get(key), str) or not obj[key].strip():
            raise SystemExit(f"Missing text for {key}")
if meta["name"] != skill.name:
    raise SystemExit("Skill name must match its directory")
if "$" + skill.name not in ui["default_prompt"].split():
    raise SystemExit("Default prompt must invoke the skill by name")
if not 25 <= len(ui["short_description"]) <= 64:
    raise SystemExit("Short description must contain 25 to 64 characters")
print("OK: skill metadata and default invocation")
