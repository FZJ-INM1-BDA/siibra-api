from typing import NamedTuple

class CuratedParcFeatureTuple(NamedTuple):
    parcellation_id: str
    feature_ids: list[str]
    spatial_feature_ids: list[str]


class PaginatedRep(NamedTuple):
    total: int
    offset: int
    count: int
    items: list
