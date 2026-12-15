import json
from enum import StrEnum
from collections.abc import Sequence
from typing import Annotated, NamedTuple

import requests
from fastapi import APIRouter, Depends, Request
from fastapi.responses import Response, StreamingResponse
from fastapi.exceptions import HTTPException
from fastapi_pagination import Page, paginate
from fastapi.background import BackgroundTasks
from nebrains.iam.client_credential import ClientCredentialsSession
from ebrains_storage.bucket import Bucket

from api.siibra_api_config import (
    SIIBRA_API_GEOMSVC_ENDPOINT,
    SIIBRA_API_SPATIAL_BACKEND,
    SIIBRA_API_SA_CLIENTID,
    SIIBRA_API_SA_CLIENTSECRET,
    SIIBRA_API_PROXY_WHITELIST,
)
from .models import (
    GeomSvcModel,
    SpatialBackendPostModel,
    SpatialBackendRespModel,
    SpatialBackendMultiRespModel,
    GeomSvcArtefactStatus,
    GeomSvcArtefactEnum,
)
from .mappings import (
    MappingArtefact,
    MetaResp,
)

router = APIRouter(tags=["spatial"])


class SpaceIDS(StrEnum):
    MNI152 = "minds/core/referencespace/v1.0.0/dafcffc5-4826-4bf1-8ff6-46b8a31ff8e2"
    COLIN27 = "minds/core/referencespace/v1.0.0/7f39f7be-445b-47c0-9791-e971c0b6d992"
    BIGBRAIN = "minds/core/referencespace/v1.0.0/a1655b99-82f1-420f-a3c2-fe80fd4c8588"
    MARMOSET = "nencki/nm/referencespace/v1.0.0/MARMOSET_NM_NISSL_2020"
    MEBRAINS = "minds/core/referencespace/v1.0.0/MEBRAINS"
    ALLENCCFV3 = "minds/core/referencespace/v1.0.0/265d32a0-3d84-40a5-926f-bf89f68212b9"
    WAXHOLM = "minds/core/referencespace/v1.0.0/d5717c4a-0fa1-46e6-918c-b8003069ade8"


_space_id_spatial_enum = {
    SpaceIDS.MNI152: "MNI 152 ICBM 2009c Nonlinear Asymmetric",
    SpaceIDS.COLIN27: "MNI Colin 27",
    SpaceIDS.BIGBRAIN: "Big Brain (Histology)",
}


@router.get("/transform")
def transform(
    from_space_id: str, to_space_id: str, x: float, y: float, z: float
) -> SpatialBackendRespModel:
    url = f"{SIIBRA_API_SPATIAL_BACKEND}/v1/transform-point"
    if (source_space := _space_id_spatial_enum.get(from_space_id)) and (
        target_space := _space_id_spatial_enum.get(to_space_id)
    ):
        resp = requests.get(
            url,
            params={
                "source_space": source_space,
                "target_space": target_space,
                "x": x,
                "y": y,
                "z": z,
            },
        )
        resp.raise_for_status()
        return resp.json()
    raise HTTPException(400, detail="from_space_id or to_space_id")


@router.post("/transform")
def transform_multi(body: SpatialBackendPostModel) -> SpatialBackendMultiRespModel:
    from_space_id, to_space_id, source_points = (
        body["from_space_id"],
        body["to_space_id"],
        body["from_points"],
    )
    url = f"{SIIBRA_API_SPATIAL_BACKEND}/v1/transform-points"
    if (source_space := _space_id_spatial_enum.get(from_space_id)) and (
        target_space := _space_id_spatial_enum.get(to_space_id)
    ):
        resp = requests.post(
            url,
            json={
                "source_space": source_space,
                "target_space": target_space,
                "source_points": source_points,
            },
        )
        resp.raise_for_status()
        return resp.json()
    raise HTTPException(400, detail="from_space_id or to_space_id")


_space_id_enum = {
    SpaceIDS.WAXHOLM: "waxholm_rat",
    SpaceIDS.ALLENCCFV3: "allenccf_v3",
    SpaceIDS.MNI152: "icbm152_nonlin_asym_2009c",
    SpaceIDS.BIGBRAIN: "bigbrain",
    SpaceIDS.MARMOSET: "marmoset",
    SpaceIDS.MEBRAINS: "mebrains",
}


def _iter_all(url: str, params: dict = None):
    sess = requests.Session()
    size = 50
    page = 1
    while True:
        resp = sess.get(
            url,
            params={
                **(params or {}),
                "page": page,
                "size": size,
            },
        )
        resp.raise_for_status()
        items: list = resp.json()["items"]
        if len(items) == 0:
            break
        yield from items
        page += 1


def get_geom_features(space_id: str, bbox: str) -> Sequence[GeomSvcModel]:
    loaded_bbox = json.loads(bbox)
    bbox_min = ",".join([str(v) for v in loaded_bbox[0]])
    bbox_max = ",".join([str(v) for v in loaded_bbox[1]])

    if space_enum := _space_id_enum.get(space_id):
        # https://geom-svc.apps.ebrains.eu/spaces/bigbrain?bbox_min=-100%2C-100%2C-100&bbox_max=100%2C100%2C100&page=1&size=50
        url = f"{SIIBRA_API_GEOMSVC_ENDPOINT}/spaces/{space_enum}"

        result = _iter_all(
            url,
            params={
                "bbox_min": bbox_min,
                "bbox_max": bbox_max,
            },
        )
        return result
    else:
        return []


@router.get("/features")
def features(space_id: str, bbox: str) -> Page[GeomSvcModel]:
    return paginate(get_geom_features(space_id, bbox))


@router.get("/geometry/{uuid:path}")
def geometries(
    uuid: str, response: Response, background_tasks: BackgroundTasks
) -> MetaResp:
    if "--" not in uuid:
        raise HTTPException(404)
    response.headers["cache-control"] = "no-cache"
    mapping_uuid, mapping_artefact = uuid.split("--", maxsplit=1)
    try:
        art = MappingArtefact(uuid=mapping_uuid, artefact=mapping_artefact)
        return art.get_artefact_urls(background_tasks=background_tasks)

    except KeyError as e:
        raise HTTPException(404) from e


class ProxySessionTuple(NamedTuple):
    cc: ClientCredentialsSession
    dp_sess: requests.Session
    rgw_sess: requests.Session


def get_proxy_dep(request: Request) -> ProxySessionTuple:
    return request.state.proxy_dep

def spatial_on_startup():
    
    cc = ClientCredentialsSession(
        SIIBRA_API_SA_CLIENTID, SIIBRA_API_SA_CLIENTSECRET, scope=["team"]
    )
    dp_sess = requests.Session()
    rgw_sess = requests.Session()
    t = ProxySessionTuple(cc=cc, dp_sess=dp_sess, rgw_sess=rgw_sess)
    return { "proxy_dep": t }

ProxyDep = Annotated[ProxySessionTuple, Depends(get_proxy_dep)]

@router.get("/proxy/{fpath:path}", include_in_schema=False)
def proxy(fpath: str, proxy_dep: ProxyDep):

    token = proxy_dep.cc.get_token()

    dp_sess = proxy_dep.dp_sess
    rgw_sess= proxy_dep.rgw_sess

    bucketname, *_rest = fpath.split("/", maxsplit=1)
    rest_fpath = "/".join(_rest)
    bucket_whitelist = (SIIBRA_API_PROXY_WHITELIST or "").split(",")

    assert bucketname in bucket_whitelist, f"{bucketname} not in allow list"
    resp = dp_sess.get(
        f"https://data-proxy.ebrains.eu/api/v1/buckets/{bucketname}/{rest_fpath}",
        params={"redirect": "False"},
        headers={
            "Authorization": f"Bearer {token}"
        },
    )
    resp.raise_for_status()
    url = resp.json()["url"]

    upstream = rgw_sess.get(url, stream=True)
    return StreamingResponse(
        upstream.iter_content(chunk_size=1024),
        status_code=upstream.status_code,
        media_type=upstream.headers.get("content-type"),
    )
