# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""ADR-0014. Один явно выбранный публичный документ YAML через stdin/stdout."""
import argparse
import datetime as dt
import hashlib
import json
import math
import sys
from copy import deepcopy

import yaml


FORMAT = "asrp.memory/v-next-1"
GROUPS = {
    "assertion": ("claim", "status", "external", "visibility", "say_en", "say_ru"),
    "qualifiers": ("as_of", "checked"),
    "provenance": ("origin", "supersedes", "derived_from", "independent_sources"),
    "measurement": ("value", "unit"),
}


class Invalid(ValueError):
    """Ошибка без фрагментов входного документа."""


def require(test):
    if not test:
        raise Invalid("Несовместимый документ или нарушена целостность")


class Loader(yaml.SafeLoader):
    def compose_node(self, parent, index):
        require(not self.check_event(yaml.AliasEvent))
        return super().compose_node(parent, index)

    def construct_mapping(self, node, deep=False):
        require(isinstance(node, yaml.MappingNode))
        result = {}
        for key_node, value_node in node.value:
            require(key_node.tag == "tag:yaml.org,2002:str")
            key = self.construct_object(key_node, deep=deep)
            require(key not in result)
            result[key] = self.construct_object(value_node, deep=deep)
        return result


def typed(value):
    """Учитывать тип, знак нуля и смещение времени. Порядок ключей хранится отдельно."""
    if isinstance(value, dict):
        require(all(type(k) is str for k in value))
        return {k: typed(v) for k, v in value.items()}
    if isinstance(value, list):
        return [typed(v) for v in value]
    if isinstance(value, dt.date):
        return (type(value).__name__, value.isoformat())
    require(type(value) in (str, int, bool, float, type(None)))
    require(type(value) is not float or math.isfinite(value))
    return (type(value).__name__, value)


def digest(value):
    data = json.dumps(typed(value), sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


def load(data):
    try:
        obj = yaml.load(data, Loader=Loader)
    except (yaml.YAMLError, KeyError, AttributeError, IndexError, TypeError, ValueError, OverflowError):
        raise Invalid("Некорректный YAML") from None
    require(isinstance(obj, dict))
    typed(obj)
    return obj


def str_unescaped(obj):
    return json.dumps(typed(obj), ensure_ascii=False)


def dump(obj):
    return yaml.safe_dump(obj, allow_unicode="\x85" not in str_unescaped(obj), sort_keys=False, width=120).encode("utf-8")


def text(value):
    return isinstance(value, str) and bool(value.strip())


def reference(locator, sources):
    if locator is None:
        return None
    require(text(locator))
    key = "s-" + digest(locator)
    sources[key] = locator
    return {"source_id": key, "relation": "cited", "support": "unknown", "availability": "unknown", "inferred": None, "level": "LEVEL_U"}


def project(fact, sources, entity):
    require(isinstance(fact, dict) and text(fact.get("id")) and text(fact.get("claim")))
    require(fact.get("visibility", "public") == "public")
    require(fact.get("status") in ("proven", "documented", "stated", "open", "refuted"))
    require(fact.get("external") in ("ok", "caveat", "no"))
    require(fact["status"] not in ("proven", "documented") or text(fact.get("source")))
    rest = deepcopy(fact)
    statement = {"id": rest.pop("id"), "revision": digest([entity, fact]), "order": list(fact)}
    for group, keys in GROUPS.items():
        statement[group] = {k: rest.pop(k) for k in keys if k in rest}
    evidence = {}
    if "source" in rest:
        evidence["source"] = reference(rest.pop("source"), sources)
    if "also" in rest:
        also = rest.pop("also")
        require(also is None or (isinstance(also, list) and all(map(text, also))))
        evidence["also"] = None if also is None else [reference(v, sources) for v in also]
    statement.update(evidence=evidence, rank=None, repetitions=[], disputes=[], extensions=rest)
    return statement


def forward(document):
    require(isinstance(document, dict) and document.get("visibility") == "public")
    require(text(document.get("entity")) and isinstance(document.get("facts"), list))
    sources = {}
    statements = [project(f, sources, document["entity"]) for f in document["facts"]]
    require(len({s["id"] for s in statements}) == len(statements))
    graph = {
        "format": FORMAT,
        "order": list(document),
        "metadata": {k: deepcopy(v) for k, v in document.items() if k != "facts"},
        "sources": sources,
        "statements": statements,
    }
    graph["checksum"] = digest(graph)
    return graph


def ordered(fields, order):
    require(isinstance(order, list) and all(isinstance(k, str) for k in order))
    require(len(fields) == len(order) and fields.keys() == set(order))
    return {k: fields[k] for k in order}


def restore(statement, sources):
    def resolve(edge):
        return None if edge is None else sources[edge["source_id"]]

    fact = {"id": statement["id"]}
    for name in (*GROUPS, "extensions"):
        fields = statement[name]
        require(isinstance(fields, dict) and fact.keys().isdisjoint(fields))
        fact.update(fields)
    evidence = statement["evidence"]
    require(isinstance(evidence, dict) and fact.keys().isdisjoint(evidence))
    if "source" in evidence:
        fact["source"] = resolve(evidence["source"])
    if "also" in evidence:
        also = evidence["also"]
        fact["also"] = None if also is None else [resolve(e) for e in also]
    return ordered(fact, statement["order"])


def reverse(graph):
    """Разрешать только точный образ forward, включая поля без аналога в v2."""
    try:
        require(isinstance(graph, dict) and graph.get("format") == FORMAT)
        require(digest({k: v for k, v in graph.items() if k != "checksum"}) == graph["checksum"])
        meta = graph["metadata"]
        require(isinstance(meta, dict) and "facts" not in meta)
        facts = [restore(s, graph["sources"]) for s in graph["statements"]]
        doc = ordered({**meta, "facts": facts}, graph["order"])
        require(forward(doc)["checksum"] == graph["checksum"])
        return deepcopy(doc)
    except (KeyError, TypeError, IndexError) as error:
        raise Invalid("Неполная структура графа") from error


VERDICTS = {
    "support": ("supports", "partial", "not_supported", "unknown", "not_applicable"),
    "availability": ("available", "unavailable", "pointer_off", "unknown"),
    "inferred": (True, False, None),
}
RANKS = (None, "normal", "preferred", "deprecated")


def one_of(value, allowed):
    require(any(type(value) is type(a) and value == a for a in allowed))


def default_verdicts(graph):
    """Копия графа, где вердикты рёбер и ранг сброшены к значениям проекции. Значения проверяются."""
    plain = deepcopy(graph)
    for statement in plain["statements"]:
        one_of(statement["rank"], RANKS)
        statement["rank"] = None
        evidence = statement["evidence"]
        require(isinstance(evidence, dict))
        for slot in ("source", "also"):
            if slot not in evidence or evidence[slot] is None:
                continue
            edges = [evidence[slot]] if slot == "source" else evidence[slot]
            require(isinstance(edges, list))
            for edge in edges:
                require(isinstance(edge, dict))
                for name, allowed in VERDICTS.items():
                    require(name in edge)
                    one_of(edge[name], allowed)
                edge.update(support="unknown", availability="unknown", inferred=None)
    return plain


def downgrade(graph):
    """Как reverse, но без вердиктов рёбер (support, availability, inferred) и rank: v-next -> v2.

    Контрольная сумма проверяется по входу. Всё остальное сверяется строго:
    повторная проекция сравнивается с графом, где эти поля сброшены к умолчаниям.
    """
    try:
        require(isinstance(graph, dict) and graph.get("format") == FORMAT)
        require(digest({k: v for k, v in graph.items() if k != "checksum"}) == graph["checksum"])
        plain = default_verdicts(graph)
        plain["checksum"] = digest({k: v for k, v in plain.items() if k != "checksum"})
        return reverse(plain)
    except (KeyError, TypeError, IndexError) as error:
        raise Invalid("Неполная структура графа") from error


def transform(mode, data):
    if mode == "reverse":
        result = reverse(load(data))
        output = dump(result)
        require(digest(load(output)) == digest(result))
        return output
    require(mode in ("forward", "check"))
    doc = load(data)
    wire = dump(forward(doc))
    graph = load(wire)
    restored = dump(reverse(graph))
    require(digest(load(restored)) == digest(doc))
    if mode == "forward":
        return wire
    metrics = {
        "facts": len(doc["facts"]),
        "sources": len(graph["sources"]),
        "fields": sum(len(f) for f in doc["facts"]),
        "semantic_equal": True,
        "byte_equal": data == restored,
    }
    return (json.dumps(metrics, sort_keys=True) + "\n").encode("ascii")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["check", "forward", "reverse"])
    args = parser.parse_args()
    try:
        output = transform(args.mode, sys.stdin.buffer.read())
    except (yaml.YAMLError, ValueError, TypeError, OverflowError, RecursionError):
        parser.exit(2, "Ошибка формата, видимости или целостности. Вывод отменён.\n")
    sys.stdout.buffer.write(output)


if __name__ == "__main__":
    main()
