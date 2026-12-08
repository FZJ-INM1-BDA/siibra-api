from api.common import (
    data_decorator,
    InsufficientParameters,
    AmbiguousParameters,
)
from api.serialization.util import instance_to_model
from api.siibra_api_config import ROLE
from api.server.spatial.api import get_geom_features
from api.common.logger import logger
from .const import CuratedParcFeatureTuple
from .data import curated_list

_curated_mapping = [
    CuratedParcFeatureTuple(
        parcellation_id=p.get("parcellation_id"),
        feature_ids=p.get("feature_ids"),
        spatial_feature_ids=p.get("spatial_feature_ids"),
    )
    for p in curated_list
]


@data_decorator(ROLE)
def get_aggregate_features(
    *,
    space_id: str = None,
    parcellation_id: str = None,
    region_id: str = None,
    **kwargs
):
    import siibra

    if parcellation_id and space_id:
        raise AmbiguousParameters("both parcellation_id and space_id defined.")

    if parcellation_id:
        
        return_arr = []
        region = siibra.get_region(parcellation_id, region_id) if region_id else None
        feature_ids = [
            f_id
            for p in _curated_mapping
            if p.parcellation_id == parcellation_id
            for f_id in p.feature_ids
        ]
        for fid in feature_ids:
            try:
                f = siibra.features.Feature.get_instance_by_id(fid)
                if "deprecated" in f.name.lower():
                    continue
                if not region:
                    return_arr.append(instance_to_model(f, detail=False))
                    continue
                if f.matches(region):
                    return_arr.append(instance_to_model(f, detail=False))
                    continue
            except Exception as e:
                logger.warning(f"Error serialising {fid}. Skipping...")
                logger.warning(e)
                continue
        return return_arr
    
    if space_id:
        return_arr = []
        bbox = f"[[-100,-100,-100],[100,100,100]]"
        features = get_geom_features(space_id, bbox)
        feature_ids = [item['name'] for item in features]
        
        for fid in feature_ids:
            try:
                f = siibra.features.Feature.get_instance_by_id(fid)
                if "deprecated" in f.name.lower():
                    continue
                return_arr.append(instance_to_model(f, detail=False))
            except Exception as e:
                logger.warning(f"Error serialising {fid}. Skipping...")
                logger.warning(e)
                continue
        return return_arr
    
    raise InsufficientParameters("require at least parcellation_id or space_id")

