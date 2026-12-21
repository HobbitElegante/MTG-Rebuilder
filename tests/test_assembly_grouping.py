from mtg_rebuilder.ui.assembly_grouping import (
    AssemblyCardFace,
    CardBucket,
    CardLeaf,
    color_bucket,
    cost_bucket,
    group_card_lines,
)


def _face(
    identity: str | None = None,
    cmc: float | None = None,
    type_line: str | None = None,
) -> AssemblyCardFace:
    return AssemblyCardFace(
        color_identity=identity, cmc=cmc, type_line=type_line
    )


def test_color_bucket_uses_identity() -> None:
    assert color_bucket(None) == "colorless"
    assert color_bucket("") == "colorless"
    assert color_bucket("w") == "W"
    assert color_bucket("WU") == "multi"
    assert color_bucket("WUBRG") == "multi"


def test_cost_bucket_formats_whole_numbers() -> None:
    assert cost_bucket(None) == "unknown"
    assert cost_bucket(0) == "0"
    assert cost_bucket(3.0) == "3"
    assert cost_bucket(0.5) == "0.5"


def test_no_keys_stays_alphabetical() -> None:
    nodes = group_card_lines(
        {"b": 1, "a": 2},
        names={"a": "zeta", "b": "alpha"},
        faces={},
        keys=(),
    )
    assert nodes == (CardLeaf("b", 1), CardLeaf("a", 2))


def test_groups_by_color_then_name() -> None:
    faces = {
        "plains": _face("W", 0, "Basic Land — Plains"),
        "bolt": _face("R", 1, "Instant"),
        "signet": _face(None, 2, "Artifact"),
        "pool": _face("GU", 0, "Land — Forest Island"),
    }
    nodes = group_card_lines(
        {"pool": 1, "bolt": 1, "signet": 1, "plains": 2},
        names={
            "plains": "Plains",
            "bolt": "Lightning Bolt",
            "signet": "Sol Ring",
            "pool": "Breeding Pool",
        },
        faces=faces,
        keys=("color",),
    )
    assert [node.bucket for node in nodes if isinstance(node, CardBucket)] == [
        "W",
        "R",
        "multi",
        "colorless",
    ]
    white = nodes[0]
    assert isinstance(white, CardBucket)
    assert white.children == (CardLeaf("plains", 2),)


def test_cost_orders_numerically_and_unknown_last() -> None:
    faces = {
        "a": _face(cmc=2),
        "b": _face(cmc=None),
        "c": _face(cmc=0.5),
        "d": _face(cmc=0),
    }
    nodes = group_card_lines(
        {"a": 1, "b": 1, "c": 1, "d": 1},
        names={"a": "A", "b": "B", "c": "C", "d": "D"},
        faces=faces,
        keys=("cost",),
    )
    assert [node.bucket for node in nodes if isinstance(node, CardBucket)] == [
        "0",
        "0.5",
        "2",
        "unknown",
    ]


def test_type_uses_front_face_and_land_bucket() -> None:
    faces = {
        "land": _face(type_line="Artifact Land"),
        "golem": _face(type_line="Artifact Creature — Golem"),
        "dfc": _face(type_line="Instant // Sorcery"),
        "blank": _face(type_line=None),
    }
    nodes = group_card_lines(
        {"land": 1, "golem": 1, "dfc": 1, "blank": 1},
        names={
            "land": "Treasure",
            "golem": "Golem",
            "dfc": "Split",
            "blank": "Mystery",
        },
        faces=faces,
        keys=("type",),
    )
    assert [node.bucket for node in nodes if isinstance(node, CardBucket)] == [
        "Creature",
        "Instant",
        "Land",
        "Other",
    ]


def test_nested_keys_follow_color_then_type() -> None:
    faces = {
        "bird": _face("W", 1, "Creature — Bird"),
        "path": _face("W", 1, "Instant"),
        "elf": _face("G", 1, "Creature — Elf"),
    }
    nodes = group_card_lines(
        {"elf": 1, "path": 1, "bird": 1},
        names={"bird": "Birds", "path": "Path", "elf": "Elf"},
        faces=faces,
        keys=("color", "type"),
    )
    assert len(nodes) == 2
    white = nodes[0]
    assert isinstance(white, CardBucket)
    assert white.bucket == "W"
    assert [child.bucket for child in white.children if isinstance(child, CardBucket)] == [
        "Creature",
        "Instant",
    ]


def test_missing_face_falls_back_to_other_buckets() -> None:
    nodes = group_card_lines(
        {"x": 1},
        names={"x": "Unknown"},
        faces={},
        keys=("color", "cost", "type"),
    )
    color = nodes[0]
    assert isinstance(color, CardBucket)
    assert color.bucket == "colorless"
    cost = color.children[0]
    assert isinstance(cost, CardBucket)
    assert cost.bucket == "unknown"
    kind = cost.children[0]
    assert isinstance(kind, CardBucket)
    assert kind.bucket == "Other"
    assert kind.children == (CardLeaf("x", 1),)
