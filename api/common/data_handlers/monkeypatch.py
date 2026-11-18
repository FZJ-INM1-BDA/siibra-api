from api.common.logger import logger


def monkeypatch_ngs():
    try:
        from neuroglancer_scripts.sharded_http_accessor import HttpShard
        import requests
        import numpy as np

        old_file_exists = HttpShard.file_exists

        def monkeypatch_file_exist(_self: HttpShard, filepath):
            try:
                return old_file_exists(_self, filepath)
            except requests.exceptions.HTTPError as e:
                if e.response.status_code != 405:
                    logger.warning(f"Not 405, will reraise{e.response.status_code}")
                    raise
            resp = _self._session.get(
                f"{_self.base_url}{filepath}", headers={"Range": "bytes=0-127"}
            )
            if resp.status_code == 404:
                return False
            resp.raise_for_status()
            return resp.status_code in (
                206,
                200,
            )

        HttpShard.file_exists = monkeypatch_file_exist

        def monkeypatched_fetch_cmc_chunk(_self: HttpShard, cmc: np.uint64):
            minishard_key = _self.get_minishard_key(cmc)
            assert minishard_key in _self.ro_minishard_dict
            return _self.ro_minishard_dict[minishard_key].fetch_cmc_chunk(cmc)

        HttpShard.fetch_cmc_chunk = monkeypatched_fetch_cmc_chunk

    except ImportError as e:
        logger.warning(
            f"monkeypatching httpshard import error. skipping monkey patching! {e}"
        )
