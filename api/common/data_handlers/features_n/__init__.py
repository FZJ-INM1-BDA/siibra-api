from pathlib import Path

from joblib import Memory

from api.common import (
    data_decorator,
    InsufficientParameters,
    AmbiguousParameters,
)
from api.siibra_api_config import ROLE
from api.server.spatial.api import get_geom_features
from api.common.logger import logger
from api.siibra_api_config import SIIBRA_API_SHARED_DIR
from .const import CuratedParcFeatureTuple, CuratedSpaceFeatureTuple, PaginatedRep
from .data import curated_list

_curated_mapping = [
    CuratedParcFeatureTuple(
        parcellation_id=p.get("parcellation_id"),
        feature_ids=p.get("feature_ids"),
        spatial_feature_ids=[
            CuratedSpaceFeatureTuple(
                space_id=item.get("space_id"),
                feature_ids=item.get("feature_ids", [])
            )
            for item in p.get("spatial_feature_ids", [])
        ],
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
    from api.serialization.util import instance_to_model

    if parcellation_id is None:
        raise InsufficientParameters(f"parcellation_id must be defined")

    return_arr = []
        
    region = siibra.get_region(parcellation_id, region_id) if region_id else None

    filtered_curated_mapping = [
        m
        for m in _curated_mapping
        if m.parcellation_id == parcellation_id
    ]

    feature_ids = [
        f_id
        for p in filtered_curated_mapping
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

    if space_id:

        spatial_feature_ids = [
            f_id
            for p in filtered_curated_mapping
            for group in p.spatial_feature_ids
            if group.space_id == space_id
            for f_id in group.feature_ids
        ]

        for fid in spatial_feature_ids:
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
    

joblibcache = Memory(Path(SIIBRA_API_SHARED_DIR), verbose=0)

@joblibcache.cache()
def _get_all_features(
    space_id: str = None,
    parcellation_id: str = None,
    region_id: str = None,
):
    import siibra
    from siibra.features.tabular import (
        BigBrainIntensityProfile,
        GeneExpressions,
        LayerwiseBigBrainIntensities
    )
    from siibra.features.dataset import EbrainsDataFeature
    from api.server.spatial.api import get_geom_features
    from api.serialization.util import instance_to_model
    
    blacklist = {
        BigBrainIntensityProfile,
        GeneExpressions,
        EbrainsDataFeature,
        LayerwiseBigBrainIntensities,
    }

    if parcellation_id and space_id:
        raise AmbiguousParameters("both parcellation_id and space_id defined.")

    if parcellation_id:
        concept = siibra.parcellations[parcellation_id]
        if region_id:
            concept = siibra.get_region(parcellation_id, region_id)

        basecls = siibra.features.Feature
        imgcls = siibra.features.image.volume_of_interest.image.Image
        leaf_cls = {k for k, v in basecls.SUBCLASSES.items() if len(v) == 1}
        ftcls_noimg = leaf_cls - set(basecls.SUBCLASSES[imgcls]) - blacklist
        # print("\n".join([f"- {cls.__name__}" for cls in ftcls_noimg]))
        features = siibra.features.get(concept, list(ftcls_noimg))

        features = [f for f in features if "deprecated" not in f.name.lower()]

        return [instance_to_model(f, detail=False).dict() for f in features]
    
    if space_id:
        bbox = f"[[-100,-100,-100],[100,100,100]]"
        features = get_geom_features(space_id, bbox)
        feature_ids = [item['name'] for item in features]
        
        return_arr = []
        for feature_id in feature_ids:
            try:
                feature = siibra.features.Feature.get_instance_by_id(feature_id)
                if "deprecated" in feature.name.lower():
                    continue
                return_arr.append(instance_to_model(feature, detail=False).dict())
            except Exception as e:
                logger.warning(f"Cannot parse {feature_id} {str(e)}. Skipping")
        return return_arr

    raise NotImplementedError

@data_decorator(ROLE)
def handle_get_all_features(
    *,
    space_id: str = None,
    parcellation_id: str = None,
    region_id: str = None,
    offset: int = None,
    count: int = None,
    **kwargs
):

    features = _get_all_features(
        space_id=space_id,
        parcellation_id=parcellation_id,
        region_id=region_id
    )


    if offset is not None and count is not None:
        wanted_features = features[offset: offset+count]
        return PaginatedRep(
            total=len(features),
            offset=offset,
            count=count,
            items=wanted_features
        )
    return features
