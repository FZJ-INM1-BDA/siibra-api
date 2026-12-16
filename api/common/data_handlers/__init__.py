from . import core
from . import features
from . import compounds
from . import vocabularies
from . import features_n

from .monkeypatch import monkeypatch_ngs

from ...siibra_api_config import ROLE

if ROLE == "all" or ROLE == "worker":
    monkeypatch_ngs()
    import siibra
    siibra.warm_cache()

