from typing import Optional, Dict
from api.models.features._basetypes.tabular import _SiibraTabularModel

class SiibraCorticalProfileModel(_SiibraTabularModel, type="cortical_profile"):
    """SiibraCorticalProfileModel"""
    unit: Optional[str]
    boundary_positions: Optional[Dict[str, float]]
    boundaries_mapped: Optional[bool]
