from fastapi import APIRouter
from fastapi_pagination import paginate, Page
from fastapi_versioning import version

from api.server import FASTAPI_VERSION
from api.siibra_api_config import ROLE
from api.server.util import SapiCustomRoute
from api.common import router_decorator
from api.common.data_handlers.features_n import get_aggregate_features
from api.models.features._basetypes.feature import FeatureModel

TAGS = ["feature_aggregate"]
"""HTTP feature tags"""

router = APIRouter(route_class=SapiCustomRoute, tags=TAGS)
"""HTTP feature router"""


@router.get("/")
@version(*FASTAPI_VERSION)
@router_decorator(ROLE, func=get_aggregate_features)
def get_all_features(
    parcellation_id: str = None, region_id: str = None, space_id: str = None, *, func
) -> Page[FeatureModel]:
    return paginate(
        func(parcellation_id=parcellation_id, space_id=space_id, region_id=region_id)
    )
