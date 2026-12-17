from typing import Any, NamedTuple, TypedDict

class CuratedSpaceFeatureTuple(NamedTuple):
    space_id: str
    feature_ids: list[str]

class CuratedParcFeatureTuple(NamedTuple):
    parcellation_id: str
    feature_ids: list[str]
    # each entry aggregates feature ids by their space:
    # {"space_id": str, "feature_ids": list[str]}
    spatial_feature_ids: list[CuratedSpaceFeatureTuple]


class PaginatedRep(TypedDict):
    total: int
    offset: int
    count: int
    items: list
