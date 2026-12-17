from fastapi import APIRouter
from fastapi_pagination import paginate, Page
from fastapi_versioning import version

from api.server import FASTAPI_VERSION
from api.siibra_api_config import ROLE
from api.server.util import SapiCustomRoute
from api.common import router_decorator
from api.common.data_handlers.features_n import get_aggregate_features, handle_get_all_features
from api.models.features._basetypes.feature import FeatureModel

TAGS = ["feature_aggregate"]
"""HTTP feature tags"""

router = APIRouter(route_class=SapiCustomRoute, tags=TAGS)
"""HTTP feature router"""


@router.get("/all")
@version(*FASTAPI_VERSION)
@router_decorator(ROLE, func=handle_get_all_features)
def get_all_features(
    parcellation_id: str = None, region_id: str = None, space_id: str = None, *, func
) -> Page[FeatureModel]:
    from fastapi_pagination import resolve_params
    from fastapi_pagination.api import create_page
    
    params = resolve_params()
    raw = params.to_raw_params()
    
    result = func(parcellation_id=parcellation_id, space_id=space_id, region_id=region_id, offset=raw.offset, count=raw.limit)
    return create_page(
        result["items"],
        total=result["total"],
        params=params
    )


@router.get("/curated")
@version(*FASTAPI_VERSION)
@router_decorator(ROLE, func=get_aggregate_features)
def get_curated_features(
    parcellation_id: str = None, region_id: str = None, space_id: str = None, *, func
) -> Page[FeatureModel]:
    return paginate(
        func(parcellation_id=parcellation_id, space_id=space_id, region_id=region_id)
    )
