"""Self-contained YAML configuration loader with recursive `inherit` merging.

Follows Coding Rule #3 in `docs/formulation_and_rules.md`: no hardcoded physical
parameters or paths in source modules; all configs inherit `configs/base.yaml`.
"""

from __future__ import annotations

import copy
from pathlib import Path
from typing import Any

try:
    import yaml  # type: ignore
except ImportError:
    yaml = None


def _strip_comment(line: str) -> str:
    """Remove inline # comments outside single/double quotes."""
    in_single = False
    in_double = False
    for idx, ch in enumerate(line):
        if ch == "'" and not in_double:
            in_single = not in_single
        elif ch == '"' and not in_single:
            in_double = not in_double
        elif ch == "#" and not in_single and not in_double:
            return line[:idx].rstrip()
    return line.rstrip()


def _parse_scalar(token: str) -> Any:
    """Convert a YAML scalar or inline list string to a Python object."""
    s = token.strip()
    if not s or s.lower() in {"null", "~", "none"}:
        return None
    if s.lower() == "true":
        return True
    if s.lower() == "false":
        return False
    if (s.startswith('"') and s.endswith('"')) or (s.startswith("'") and s.endswith("'")):
        return s[1:-1]
    if s.startswith("[") and s.endswith("]"):
        inner = s[1:-1].strip()
        if not inner:
            return []
        return [_parse_scalar(part) for part in inner.split(",")]
    try:
        if "." not in s and "e" not in s.lower():
            return int(s)
        return float(s)
    except ValueError:
        return s


def _tokenize_lines(text: str) -> list[tuple[int, str]]:
    """Return non-empty (indent, content) pairs from YAML text."""
    tokens: list[tuple[int, str]] = []
    for raw in text.splitlines():
        cleaned = _strip_comment(raw)
        if not cleaned.strip():
            continue
        indent = len(cleaned) - len(cleaned.lstrip(" "))
        tokens.append((indent, cleaned.strip()))
    return tokens


def _parse_block(tokens: list[tuple[int, str]], idx: int, base_indent: int) -> tuple[Any, int]:
    """Recursively parse either a YAML mapping or sequence block."""
    if idx >= len(tokens):
        return {}, idx
    if tokens[idx][1].startswith("- "):
        return _parse_list(tokens, idx, base_indent)
    return _parse_dict(tokens, idx, base_indent)


def _parse_dict(tokens: list[tuple[int, str]], idx: int, base_indent: int) -> tuple[dict[str, Any], int]:
    """Parse a YAML dictionary block."""
    result: dict[str, Any] = {}
    while idx < len(tokens):
        indent, content = tokens[idx]
        if indent < base_indent or content.startswith("- "):
            break
        key, sep, rest = content.partition(":")
        if not sep:
            raise ValueError(f"Invalid YAML mapping line: {content!r}")
        key = key.strip()
        rest = rest.strip()
        idx += 1
        if rest:
            result[key] = _parse_scalar(rest)
        else:
            if idx < len(tokens) and tokens[idx][0] > indent:
                child, idx = _parse_block(tokens, idx, tokens[idx][0])
                result[key] = child
            else:
                result[key] = {}
    return result, idx


def _parse_list(tokens: list[tuple[int, str]], idx: int, base_indent: int) -> tuple[list[Any], int]:
    """Parse a YAML sequence block (supports scalar items and dict items)."""
    items: list[Any] = []
    while idx < len(tokens):
        indent, content = tokens[idx]
        if indent < base_indent or not content.startswith("- "):
            break
        after_dash = content[2:].strip()
        idx += 1
        if not after_dash:
            if idx < len(tokens) and tokens[idx][0] > indent:
                child, idx = _parse_block(tokens, idx, tokens[idx][0])
                items.append(child)
            else:
                items.append(None)
        elif ":" in after_dash and not after_dash.startswith(("'", '"', "[")):
            k, _, v = after_dash.partition(":")
            item_dict: dict[str, Any] = {}
            v_str = v.strip()
            if v_str:
                item_dict[k.strip()] = _parse_scalar(v_str)
            elif idx < len(tokens) and tokens[idx][0] > indent:
                child, idx = _parse_block(tokens, idx, tokens[idx][0])
                item_dict[k.strip()] = child
            else:
                item_dict[k.strip()] = {}
            if idx < len(tokens) and tokens[idx][0] > indent and not tokens[idx][1].startswith("- "):
                extra, idx = _parse_dict(tokens, idx, tokens[idx][0])
                item_dict.update(extra)
            items.append(item_dict)
        else:
            items.append(_parse_scalar(after_dash))
    return items, idx


def parse_yaml_text(text: str) -> dict[str, Any]:
    """Parse YAML text into a dictionary."""
    if yaml is not None:
        loaded = yaml.safe_load(text)
        return loaded if isinstance(loaded, dict) else {}
    tokens = _tokenize_lines(text)
    if not tokens:
        return {}
    parsed, _ = _parse_dict(tokens, 0, tokens[0][0])
    return parsed


def _format_scalar(val: Any) -> str:
    """Format a Python scalar for readable YAML output."""
    if val is None:
        return "null"
    if isinstance(val, bool):
        return "true" if val else "false"
    if isinstance(val, (int, float)):
        return repr(val)
    s = str(val)
    if any(c in s for c in [":", "#", "[", "]"]) or s == "" or s.strip() != s:
        return f'"{s}"'
    return f'"{s}"'


def _dump_lines(obj: Any, indent: int = 0) -> list[str]:
    """Recursively serialize a Python dict/list to YAML lines."""
    pad = "  " * indent
    lines: list[str] = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(v, dict) and v:
                lines.append(f"{pad}{k}:")
                lines.extend(_dump_lines(v, indent + 1))
            elif isinstance(v, list) and v:
                lines.append(f"{pad}{k}:")
                lines.extend(_dump_lines(v, indent + 1))
            else:
                lines.append(f"{pad}{k}: {_format_scalar(v)}")
    elif isinstance(obj, list):
        for item in obj:
            if isinstance(item, dict) and item:
                sub = _dump_lines(item, indent + 1)
                first = sub[0].lstrip()
                lines.append(f"{pad}- {first}")
                lines.extend(sub[1:])
            elif isinstance(item, list):
                lines.append(f"{pad}- [{', '.join(_format_scalar(x) for x in item)}]")
            else:
                lines.append(f"{pad}- {_format_scalar(item)}")
    return lines


def deep_merge(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    """Deep-merge override mapping onto base mapping without mutating inputs."""
    merged = copy.deepcopy(base)
    for k, v in override.items():
        if isinstance(v, dict) and isinstance(merged.get(k), dict):
            merged[k] = deep_merge(merged[k], v)
        else:
            merged[k] = copy.deepcopy(v)
    return merged


def load_config(path: str | Path) -> dict[str, Any]:
    """Load a YAML config file, resolving `inherit:` relative to its directory."""
    cfg_path = Path(path).resolve()
    raw = parse_yaml_text(cfg_path.read_text(encoding="utf-8"))
    inherit_rel = raw.pop("inherit", None)
    if inherit_rel:
        parent_path = (cfg_path.parent / str(inherit_rel)).resolve()
        parent_cfg = load_config(parent_path)
        merged = deep_merge(parent_cfg, raw)
    else:
        merged = raw
    merged.setdefault("_meta", {})
    merged["_meta"]["config_path"] = str(cfg_path)
    return merged


def save_config_snapshot(cfg: dict[str, Any], out_path: str | Path) -> Path:
    """Freeze and save a configuration snapshot YAML for reproducibility (Step 3)."""
    target = Path(out_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    clean_cfg = {k: v for k, v in cfg.items() if k != "_meta"}
    if yaml is not None:
        text = yaml.safe_dump(clean_cfg, sort_keys=False, allow_unicode=True)
    else:
        text = "\n".join(_dump_lines(clean_cfg)) + "\n"
    target.write_text(text, encoding="utf-8")
    return target
