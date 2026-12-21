"""Subgroup assembly-plan card lines by color, mana value, or type.

Deck grouping stays outside this helper. Checked options nest in a fixed
order — color, then cost, then type — so the same cards land in the same
place no matter which box was ticked first. Color uses color identity
(WUBRG, then multicolor, then colorless), which is how the rest of the
app talks about a card's colors.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from typing import Literal

from mtg_rebuilder.ui.deck_cards_display import (
    CARD_TYPE_GROUP_ORDER,
    primary_card_type,
)

GroupKey = Literal["color", "cost", "type"]

COLOR_BUCKET_ORDER = ("W", "U", "B", "R", "G", "multi", "colorless")
COST_UNKNOWN = "unknown"

TYPE_LABEL_KEYS = {
    "Creature": "decks.stats.type.creature",
    "Instant": "decks.stats.type.instant",
    "Sorcery": "decks.stats.type.sorcery",
    "Artifact": "decks.stats.type.artifact",
    "Enchantment": "decks.stats.type.enchantment",
    "Planeswalker": "decks.stats.type.planeswalker",
    "Battle": "decks.stats.type.battle",
    "Land": "decks.stats.type.land",
    "Other": "decks.cards.group.other",
}


@dataclass(frozen=True)
class AssemblyCardFace:
    color_identity: str | None = None
    cmc: float | None = None
    type_line: str | None = None


@dataclass(frozen=True)
class CardLeaf:
    card_id: str
    qty: int


@dataclass(frozen=True)
class CardBucket:
    key: GroupKey
    bucket: str
    children: tuple[CardBucket | CardLeaf, ...]


def color_bucket(color_identity: str | None) -> str:
    letters = [
        letter
        for letter in "WUBRG"
        if letter in (color_identity or "").upper()
    ]
    if not letters:
        return "colorless"
    if len(letters) == 1:
        return letters[0]
    return "multi"


def cost_bucket(cmc: float | None) -> str:
    if cmc is None:
        return COST_UNKNOWN
    value = float(cmc)
    if value.is_integer():
        return str(int(value))
    return f"{value:g}"


def group_card_lines(
    cards: Mapping[str, int],
    *,
    names: Mapping[str, str],
    faces: Mapping[str, AssemblyCardFace],
    keys: Sequence[GroupKey],
) -> tuple[CardBucket | CardLeaf, ...]:
    """Nest ``card_id → qty`` under the requested keys. Empty keys stay flat."""
    ordered = sorted(
        cards.items(),
        key=lambda item: (names.get(item[0], item[0]).casefold(), item[0]),
    )
    if not keys:
        return tuple(CardLeaf(card_id, qty) for card_id, qty in ordered)
    key = keys[0]
    buckets: dict[str, dict[str, int]] = {}
    for card_id, qty in ordered:
        face = faces.get(card_id, AssemblyCardFace())
        bucket = _bucket_id(key, face)
        buckets.setdefault(bucket, {})[card_id] = qty
    nodes: list[CardBucket] = []
    for bucket in _sorted_bucket_ids(key, buckets):
        children = group_card_lines(
            buckets[bucket],
            names=names,
            faces=faces,
            keys=keys[1:],
        )
        nodes.append(CardBucket(key=key, bucket=bucket, children=children))
    return tuple(nodes)


def _bucket_id(key: GroupKey, face: AssemblyCardFace) -> str:
    if key == "color":
        return color_bucket(face.color_identity)
    if key == "cost":
        return cost_bucket(face.cmc)
    return primary_card_type(face.type_line)


def _sorted_bucket_ids(key: GroupKey, buckets: Mapping[str, object]) -> list[str]:
    if key == "color":
        order = {name: index for index, name in enumerate(COLOR_BUCKET_ORDER)}
        return sorted(buckets, key=lambda item: order.get(item, len(order)))
    if key == "cost":
        return sorted(buckets, key=_cost_sort_key)
    order = {name: index for index, name in enumerate(CARD_TYPE_GROUP_ORDER)}
    return sorted(buckets, key=lambda item: order.get(item, len(order)))


def _cost_sort_key(bucket: str) -> tuple[int, float]:
    if bucket == COST_UNKNOWN:
        return (1, 0.0)
    return (0, float(bucket))
