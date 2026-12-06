#!/usr/bin/env python3
"""Search Designer's metadata catalog without launching or modifying Designer."""
import argparse
import json
from pathlib import Path
import re
import sys


def normalize(value):
    return re.sub(r"[\s_\-/]+", " ", str(value).casefold()).strip()


def search_nodes(catalog, query="", kind="compositing", category="", limit=20):
    """Return catalog node objects, ranked by exact identifier/label then tokens."""
    normalized = normalize(query)
    tokens = normalized.split()
    matches = []
    for node in catalog["nodes"]:
        if kind != "all" and node["kind"] != kind:
            continue
        if category and normalize(category) not in normalize(node.get("category", "")):
            continue
        fields = [node.get(key, "") for key in
                  ("resource_id", "identifier", "label", "package", "category", "tags")]
        fields += node.get("search_aliases", [])
        haystack = normalize(" ".join(str(field) for field in fields))
        if not all(token in haystack for token in tokens):
            continue
        exact_fields = [normalize(node.get(key, "")) for key in ("resource_id", "identifier", "label")]
        rank = 100 if normalized and normalized in exact_fields else 0
        rank += 25 if normalized and any(field.startswith(normalized) for field in exact_fields) else 0
        rank += 10 if normalized and normalized in normalize(node.get("label", "")) else 0
        matches.append((-rank, node["label"].casefold(), node["package"], node["resource_id"], node))
    matches.sort(key=lambda match: match[:4])
    result = [match[4] for match in matches]
    return result if limit == 0 else result[:limit]


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="*", help="English or Chinese search words; all words must match")
    parser.add_argument("--catalog", type=Path, default=Path(__file__).resolve().parent.parent / "references/node-catalog.json")
    parser.add_argument("--kind", choices=("compositing", "function", "all"), default="compositing")
    parser.add_argument("--category", default="")
    parser.add_argument("--limit", type=int, default=20, help="Maximum results, 0 for all")
    parser.add_argument("--json", action="store_true", help="Print JSON, including inputs, outputs and parameters")
    parser.add_argument("--details", action="store_true", help="Print port identifiers and parameter summaries")
    args = parser.parse_args()
    if args.limit < 0:
        parser.error("--limit must be >= 0")
    try:
        catalog = json.loads(args.catalog.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        parser.error("Cannot read catalog: {}".format(exc))
    query = " ".join(args.query)
    all_matches = search_nodes(catalog, query, args.kind, args.category, limit=0)
    matches = all_matches if args.limit == 0 else all_matches[:args.limit]
    if args.json:
        print(json.dumps({"query": query, "total_matches": len(all_matches), "returned": len(matches),
                          "packages_root": catalog["source"]["packages_root"], "nodes": matches}, ensure_ascii=False, indent=2))
    else:
        print("{} matches; showing {}".format(len(all_matches), len(matches)))
        for node in matches:
            print("\n{} [{}; {}]".format(node["label"], node["kind"], node["category"] or "uncategorized"))
            print("  package:     {}".format(node["package"]))
            print("  library_url: {}".format(node["library_url"]))
            print("  resource_id: {}".format(node["resource_id"]))
            if args.details:
                for key in ("inputs", "outputs", "parameters"):
                    print("  {}:".format(key))
                    for prop in node[key]:
                        default = " default=" + json.dumps(prop["default"], ensure_ascii=False) if "default" in prop else ""
                        print("    {} ({}){}".format(prop["id"] if prop["id"] is not None else "<return>", prop["type"], default))
                        if prop.get("enum"):
                            print("      " + "; ".join("{}={}".format(pair["value"], pair["label"]) for pair in prop["enum"]))
                        if prop.get("visible_if"):
                            print("      visible_if: " + prop["visible_if"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
