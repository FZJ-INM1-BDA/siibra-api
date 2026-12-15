from typing import Literal, NamedTuple, Callable
import re

from .const import Mapping, WfEnum, NUTIL_PARAM_KEY, NutilParam, DATUM_FMT_KEY, GEOMSVC_DATUM_NS
from api.common.logger import logger as general_logger


# since paths will be exposed to the frontend, will be easier if the path matches that in the bucket
lsfm_paths = [
    "derivatives/sub-PV27/sub-PV27_space-CCFv3_desc-cellCentroids_coords.tsv",
    "derivatives/sub-PV28/sub-PV28_space-CCFv3_desc-cellCentroids_coords.tsv",
    "derivatives/sub-PV29/sub-PV29_space-CCFv3_desc-cellCentroids_coords.tsv",
    "derivatives/sub-PV30/sub-PV30_space-CCFv3_desc-cellCentroids_coords.tsv",
    "derivatives/sub-PV31/sub-PV31_space-CCFv3_desc-cellCentroids_coords.tsv",
    "derivatives/sub-SST38/sub-SST38_space-CCFv3_desc-cellCentroids_coords.tsv",
    "derivatives/sub-SST40/sub-SST40_space-CCFv3_desc-cellCentroids_coords.tsv",
    "derivatives/sub-SST42/sub-SST42_space-CCFv3_desc-cellCentroids_coords.tsv",
    "derivatives/sub-VIP17/sub-VIP17_space-CCFv3_desc-cellCentroids_coords.tsv",
    "derivatives/sub-VIP21/sub-VIP21_space-CCFv3_desc-cellCentroids_coords.tsv",
    "derivatives/sub-VIP22/sub-VIP22_space-CCFv3_desc-cellCentroids_coords.tsv",
    "derivatives/sub-VIP37/sub-VIP37_space-CCFv3_desc-cellCentroids_coords.tsv",
]


def _extract_sub(p: str):
    _, sub, *_ = p.split("/")
    return sub


mapping_list = [
    Mapping(
        uuid="doi.org/10.25493/19ED-N2A",
        uuid_aliases=[
            "d-019f935b-9b63-4f59-98c0-a49e035eb426",
            "019f935b-9b63-4f59-98c0-a49e035eb426",
        ],
        base="https://data-proxy.ebrains.eu/api/v1/buckets/d-019f935b-9b63-4f59-98c0-a49e035eb426/",
        paths=lsfm_paths,
        path_alias_mapping={_extract_sub(p): p for p in lsfm_paths},
        use_wf={
            "default": WfEnum.TSV,
            DATUM_FMT_KEY: {
                "modality": "neuronal markers"
            }
        }
    ),
    Mapping(
        uuid="doi.org/10.25493/BT8X-FN9",
        uuid_aliases=[
            "c25f0a96-cdf0-4277-ba3c-495de13f3ccd",
        ],
        base="https://data-proxy.ebrains.eu/api/v1/buckets/p4791e-ext-d000033_PVMouseExtraction_pub/",
        paths=[
            "Nutil_Quantifier_analysis/81264/Output_dir/Coordinates/3D_combined.json",
            "Nutil_Quantifier_analysis/81265/Output_dir_brainstem/Coordinates/3D_combined.json",
            "Nutil_Quantifier_analysis/81265/Output_dir/Coordinates/3D_combined.json",
            "Nutil_Quantifier_analysis/81266/Output_dir/Coordinates/3D_combined.json",
            "Nutil_Quantifier_analysis/81267/Output_dir_colliculi/Coordinates/3D_combined.json",
            "Nutil_Quantifier_analysis/81267/Output_dir/Coordinates/3D_combined.json",
        ],
        path_alias_mapping={
            "81264": "Nutil_Quantifier_analysis/81264/Output_dir/Coordinates/3D_combined.json",
            "81265_brainstem": "Nutil_Quantifier_analysis/81265/Output_dir_brainstem/Coordinates/3D_combined.json",
            "81265": "Nutil_Quantifier_analysis/81265/Output_dir/Coordinates/3D_combined.json",
            "81266": "Nutil_Quantifier_analysis/81266/Output_dir/Coordinates/3D_combined.json",
            "81267_colliculi": "Nutil_Quantifier_analysis/81267/Output_dir_colliculi/Coordinates/3D_combined.json",
            "81267": "Nutil_Quantifier_analysis/81267/Output_dir/Coordinates/3D_combined.json",
        },
        use_wf={
            "default": WfEnum.NUTIL_JSON,
            NUTIL_PARAM_KEY: NutilParam(space="allenccfv3"),
            DATUM_FMT_KEY: {
                "modality": "labelled cells"
            }
        }
    ),

    
    Mapping(
        uuid="doi.org/10.25493/KR92-C33",
        uuid_aliases=[
            "d56d6bd3-1b24-4f1e-97c3-637bf8e9231b",
        ],
        base="https://data-proxy.ebrains.eu/api/v1/buckets/p4791e-ext-d000034_PVRatExtraction_pub/",
        paths=[
            "Nutil_Quantifier_analysis/25203/Output_dir/Coordinates/3D_combined.json",
            "Nutil_Quantifier_analysis/25204/Output_dir/Coordinates/3D_combined.json",
            "Nutil_Quantifier_analysis/25205/Output_dir/Coordinates/3D_combined.json",
            "Nutil_Quantifier_analysis/25206/Output_dir/Coordinates/3D_combined.json",
        ],
        path_alias_mapping={
            "25203": "Nutil_Quantifier_analysis/25203/Output_dir/Coordinates/3D_combined.json",
            "25204": "Nutil_Quantifier_analysis/25204/Output_dir/Coordinates/3D_combined.json",
            "25205": "Nutil_Quantifier_analysis/25205/Output_dir/Coordinates/3D_combined.json",
            "25206": "Nutil_Quantifier_analysis/25206/Output_dir/Coordinates/3D_combined.json",
        },
        use_wf={
            "default": WfEnum.NUTIL_JSON,
            NUTIL_PARAM_KEY: NutilParam(space="waxholm"),
            DATUM_FMT_KEY: {
                "modality": "labelled cells"
            }
        }
    ),
    
    Mapping(
        uuid="doi.org/10.25493/JWTF-PAB",
        uuid_aliases=[
            "73c1fa55-d099-4854-8cda-c9a403c6080a",
        ],
        base="https://data-proxy.ebrains.eu/api/v1/buckets/reference-atlas-data/temp/",
        paths=[
            "geomsvc-data/B20_7300.centroids.tsv",
        ],
        path_alias_mapping={
            "94c92ffa642b3cf4eb2c2f39f3baf16f": "geomsvc-data/B20_7300.centroids.tsv",
        },
        use_wf={
            "default": WfEnum.TSV,
            DATUM_FMT_KEY: {
                "modality": "cell detections"
            }
        }
    ),
    
    Mapping(
        uuid="doi.org/10.25493/Y7J0-8S9",
        uuid_aliases=[
            "494818fa-9126-4432-a167-52ff02534a8b",
        ],
        base="https://data.kg.ebrains.eu/zip?container=https://data-proxy.ebrains.eu/api/v1/buckets/d-494818fa-9126-4432-a167-52ff02534a8b?prefix=",
        paths=[
            "sub-chenonceau/derivatives/sub-chenonceau_space-MNI152NLin2009cAsym_model-global-tractography_desc-deep-white-matter-atlas.trx",
        ],
        path_alias_mapping={
            "icbm152": "sub-chenonceau/derivatives/sub-chenonceau_space-MNI152NLin2009cAsym_model-global-tractography_desc-deep-white-matter-atlas.trx",
        },
        use_wf={
            "default": WfEnum.TRX_ZIP,
        }
    ),
]


# Rodent tract-tracing point distributions, from siibra-configurations commit
# 9af9d15 (features/tabular/point_distribution/tracer_distribution). Each dataset
# lives in its own data-proxy bucket d-<dsv-uuid>. The sibling CSVs hold voxel-space
# coordinates and the ingestion service does not apply the space affine, so we point
# at the Nutil JSON next to each CSV (same stem, .json) and use the NUTIL_JSON
# workflow, which applies the per-space transform.
# DOIs resolved via the EBRAINS KG public search API.
class TracerDataset(NamedTuple):
    doi: str
    dsv_uuid: str
    space: Literal["allenccfv3", "waxholm"]
    files: dict[str, str]
    """path_alias -> path (relative to the dataset bucket)"""


tracer_datasets = [
    TracerDataset(
        "doi.org/10.25493/TH1N-V8P",
        "08545586-ca25-474f-8d3a-ae654cdf0d9e",
        "waxholm",
        {
            "M02_BDA": "M02/BDA/M02_BDA.json",
            "M18_BDA": "M18/BDA/M18_BDA.json",
            "M20_Fr": "M20/Fr/M20_Fr.json",
            "M21_Fr": "M21/Fr/M21_Fr.json",
            "M22_Fr": "M22/Fr/M22.json",
            "M23_Fr": "M23/Fr/M23_Fr.json",
            "M25_BDA": "M25/BDA/M25_BDA.json",
            "M26_Fr": "M26/Fr/M26_Fr.json",
            "M27_Fr": "M27/Fr/M27_Fr.json",
            "M28_Fr": "M28/Fr/M28_Fr.json",
            "M02_Fr": "M02/Fr/M02_Fr.json",
            "M18_Fr": "M18/Fr/M18_Fr.json",
            "M20_BDA": "M20/BDA/M20_BDA.json",
            "M21_BDA": "M21/BDA/M21_BDA.json",
            "M22_BDA": "M22/BDA/M22_BDA.json",
            "M23_BDA": "M23/BDA/M23_BDA.json",
            "M25_Fr": "M25/Fr/M25_Fr.json",
            "M26_BDA": "M26/BDA/M26_BDA.json",
            "M27_BDA": "M27/BDA/M27_BDA.json",
            "M28_BDA": "M28/BDA/M28_BDA.json",
            "SS39_BDA": "SS39/BDA/SS39_BDA.json",
            "SS40_BDA": "SS40/BDA/SS40_BDA.json",
            "SS42_BDA": "SS42/BDA/SS42_BDA.json",
            "SS43_BDA": "SS43/BDA/SS43_BDA.json",
            "SS45_BDA": "SS45/BDA/SS45_BDA.json",
            "SS46_BDA": "SS46/BDA/SS46_BDA.json",
            "SS47_BDA": "SS47/BDA/SS47_BDA.json",
            "SS48_BDA": "SS48/BDA/SS48_BDA.json",
            "SS49_BDA": "SS49/BDA/SS49_BDA.json",
            "SS50_BDA": "SS50/BDA/SS50_BDA.json",
            "SS39_Fr": "SS39/Fr/SS39_Fr.json",
            "SS40_Fr": "SS40/Fr/SS40_Fr.json",
            "SS42_Fr": "SS42/Fr/SS42_Fr.json",
            "SS43_Fr": "SS43/Fr/SS43_Fr.json",
            "SS45_Fr": "SS45/Fr/SS45_Fr.json",
            "SS46_Fr": "SS46/Fr/SS46_Fr.json",
            "SS47_Fr": "SS47/Fr/SS47_Fr.json",
            "SS48_Fr": "SS48/Fr/SS48_Fr.json",
            "SS49_Fr": "SS49/Fr/SS49_Fr.json",
            "SS50_Fr": "SS50/Fr/SS50_Fr.json",
        },
    ),
    TracerDataset(
        "doi.org/10.25493/HWJY-RDV",
        "0c0b9038-7175-4ac0-a183-28c52675202d",
        "allenccfv3",
        {
            "287599685_Caudoputamen": "287599685/287599685_Caudoputamen.json",
            "287599685_PontineNuclei": "287599685/287599685_PontineNuclei.json",
            "287599685_SuperiorColliculus": "287599685/287599685_SuperiorColliculus.json",
            "287599685_Thalamus": "287599685/287599685_Thalamus.json",
            "591612976_Caudoputamen": "591612976/591612976_Caudoputamen.json",
            "591612976_PontineNuclei": "591612976/591612976_PontineNuclei.json",
            "591612976_SuperiorColliculus": "591612976/591612976_SuperiorColliculus.json",
            "591612976_Thalamus": "591612976/591612976_Thalamus.json",
            "159888336_Caudoputamen": "159888336/159888336_Caudoputamen.json",
            "159888336_PontineNuclei": "159888336/159888336_PontineNuclei.json",
            "159888336_SuperiorColliculus": "159888336/159888336_SuperiorColliculus.json",
            "159888336_Thalamus": "159888336/159888336_Thalamus.json",
            "297652799_Caudoputamen": "297652799/297652799_Caudoputamen.json",
            "297652799_PontineNuclei": "297652799/297652799_PontineNuclei.json",
            "297652799_SuperiorColliculus": "297652799/297652799_SuperiorColliculus.json",
            "297652799_Thalamus": "297652799/297652799_Thalamus.json",
            "297948420_Caudoputamen": "297948420/297948420_Caudoputamen.json",
            "297948420_PontineNuclei": "297948420/297948420_PontineNuclei.json",
            "297948420_SuperiorColliculus": "297948420/297948420_SuperiorColliculus.json",
            "297948420_Thalamus": "297948420/297948420_Thalamus.json",
            "297951732_Caudoputamen": "297951732/297951732_Caudoputamen.json",
            "297951732_PontineNuclei": "297951732/297951732_PontineNuclei.json",
            "297951732_SuperiorColliculus": "297951732/297951732_SuperiorColliculus.json",
            "297951732_Thalamus": "297951732/297951732_Thalamus.json",
            "303615412_Caudoputamen": "303615412/303615412_Caudoputamen.json",
            "303615412_PontineNuclei": "303615412/303615412_PontineNuclei.json",
            "303615412_SuperiorColliculus": "303615412/303615412_SuperiorColliculus.json",
            "303615412_Thalamus": "303615412/303615412_Thalamus.json",
            "182089608_Caudoputamen": "182089608/182089608_Caudoputamen.json",
            "182089608_PontineNuclei": "182089608/182089608_PontineNuclei.json",
            "182089608_SuperiorColliculus": "182089608/182089608_SuperiorColliculus.json",
            "182089608_Thalamus": "182089608/182089608_Thalamus.json",
            "166269090_Caudoputamen": "166269090/166269090_Caudoputamen.json",
            "166269090_PontineNuclei": "166269090/166269090_PontineNuclei.json",
            "166269090_SuperiorColliculus": "166269090/166269090_SuperiorColliculus.json",
            "166269090_Thalamus": "166269090/166269090_Thalamus.json",
            "297946935_Caudoputamen": "297946935/297946935_Caudoputamen.json",
            "297946935_PontineNuclei": "297946935/297946935_PontineNuclei.json",
            "297946935_SuperiorColliculus": "297946935/297946935_SuperiorColliculus.json",
            "297946935_Thalamus": "297946935/297946935_Thalamus.json",
            "606785720_Caudoputamen": "606785720/606785720_Caudoputamen.json",
            "606785720_PontineNuclei": "606785720/606785720_PontineNuclei.json",
            "606785720_SuperiorColliculus": "606785720/606785720_SuperiorColliculus.json",
            "606785720_Thalamus": "606785720/606785720_Thalamus.json",
        },
    ),
    TracerDataset(
        "doi.org/10.25493/W8MG-X2R",
        "4c9e5b3f-505f-4218-82e3-d3d0723e5e9f",
        "waxholm",
        {
            "D40_BDA": "D40/BDA/D40_BDA.json",
            "D40_Fr": "D40/Fr/D40_Fr.json",
            "D41_BDA": "D41/BDA/D41_BDA.json",
            "D41_Fr": "D41/Fr/D41_Fr.json",
            "D42_BDA": "D42/BDA/D42_BDA.json",
            "D42_Fr": "D42/Fr/D42_Fr.json",
            "D43_BDA": "D43/BDA/D43_BDA.json",
            "D43_Fr": "D43/Fr/D43_Fr.json",
            "D44_BDA": "D44/BDA/D44_BDA.json",
            "D44_Fr": "D44/Fr/D44_Fr.json",
            "D45_BDA": "D45/BDA/D45_BDA.json",
            "D45_Fr": "D45/Fr/D45_Fr.json",
            "D46_BDA": "D46/BDA/D46_BDA.json",
            "D46_Fr": "D46/Fr/D46_Fr.json",
            "D48_BDA": "D48/BDA/D48_BDA.json",
            "D48_Fr": "D48/Fr/D48_Fr.json",
            "D49_BDA": "D49/BDA/D49_BDA.json",
            "D49_Fr": "D49/Fr/D49_Fr.json",
            "D51_BDA": "D51/BDA/D51_BDA.json",
            "D51_Fr": "D51/Fr/D51_Fr.json",
            "D52_BDA": "D52/BDA/D52_BDA.json",
            "D52_Fr": "D52/Fr/D52_Fr.json",
            "D53_BDA": "D53/BDA/D53_BDA.json",
            "D53_Fr": "D53/Fr/D53_Fr.json",
            "D55_BDA": "D55/BDA/D55_BDA.json",
            "D55_Fr": "D55/Fr/D55_Fr.json",
        },
    ),
    TracerDataset(
        "doi.org/10.25493/ZSZ9-3NN",
        "4e6735fa-ec66-42f0-a6bf-850ad9c8ae97",
        "waxholm",
        {
            "R101_WGA": "R101/WGA/R101_WGA.json",
            "R102_BDA": "R102/BDA/R102_BDA.json",
            "R103_WGA": "R103/WGA/R103_WGA.json",
            "R105_WGA": "R105/WGA/R105_WGA.json",
            "R106_Pha": "R106/Pha/R106_Pha.json",
            "R109_Pha": "R109/Pha/R109_Pha.json",
            "R113_BDA": "R113/BDA/R113_BDA.json",
            "R115_BDA": "R115/BDA/R115_BDA.json",
            "R117_BDA": "R117/BDA/R117_BDA.json",
            "R121_Fr": "R121/Fr/R121_Fr.json",
            "R123_BDA": "R123/BDA/R123_BDA.json",
            "R124_BDA": "R124/BDA/R124_BDA.json",
            "R118_BDA": "R118/BDA/R118_BDA.json",
            "R119_BDA": "R119/BDA/R119_BDA.json",
            "R120_BDA": "R120/BDA/R120_BDA.json",
            "R121_BDA": "R121/BDA/R121_BDA.json",
        },
    ),
    TracerDataset(
        "doi.org/10.25493/11HT-S4B",
        "605bbc59-8b6c-4621-94f1-7686ff9600b2",
        "allenccfv3",
        {
            "littermate-control_19423_3_MOp-MOs": "littermate-controls/littermate-control_19423_3_MOp-MOs.json",
            "littermate-control_11796_9_MOp-MOs": "littermate-controls/littermate-control_11796_9_MOp-MOs.json",
            "littermate-control_11796_8_MOp-MOs": "littermate-controls/littermate-control_11796_8_MOp-MOs.json",
            "littermate-control_19423_2_MOp-MOs": "littermate-controls/littermate-control_19423_2_MOp-MOs.json",
            "Nex-cKO_19423_4_MOp-MOs": "Nex-cKO/Nex-cKO_19423_4_MOp-MOs.json",
            "WT-control_127084296_MOp": "WT-controls/WT-control_127084296_MOp.json",
            "WT-control_100141780_MOp": "WT-controls/WT-control_100141780_MOp.json",
            "Nex-cKO_19423_6_SSp": "Nex-cKO/Nex-cKO_19423_6_SSp.json",
            "WT-control_127866392_SSPbfd": "WT-controls/WT-control_127866392_SSPbfd.json",
            "WT-control_114292355_SSPll": "WT-controls/WT-control_114292355_SSPll.json",
            "WT-control_114290938_SSPm": "WT-controls/WT-control_114290938_SSPm.json",
            "Nex-cKO_11431_7_SSpm": "Nex-cKO/Nex-cKO_11431_7_SSpm.json",
            "WT-control_126908007_SSPn": "WT-controls/WT-control_126908007_SSPn.json",
            "Nex-cKO_11431_1_SSpn": "Nex-cKO/Nex-cKO_11431_1_SSpn.json",
            "WT-control_112229814_SSpul": "WT-controls/WT-control_112229814_SSpul.json",
            "Nex-cKO_19423_7_SSpul": "Nex-cKO/Nex-cKO_19423_7_SSpul.json",
            "WT-control_112952510_MOs": "WT-controls/WT-control_112952510_MOs.json",
            "WT-control_141603190_MOs": "WT-controls/WT-control_141603190_MOs.json",
            "WT-control_141602484_MOs": "WT-controls/WT-control_141602484_MOs.json",
            "WT-control_585025284_MOs": "WT-controls/WT-control_585025284_MOs.json",
            "littermate-control_11643_13_MOs": "littermate-controls/littermate-control_11643_13_MOs.json",
            "littermate-control_18035_7_MOs": "littermate-controls/littermate-control_18035_7_MOs.json",
            "littermate-control_18035_2_MOs": "littermate-controls/littermate-control_18035_2_MOs.json",
            "littermate-control_11796_2_MOs": "littermate-controls/littermate-control_11796_2_MOs.json",
            "littermate-control_18035_1_MOs": "littermate-controls/littermate-control_18035_1_MOs.json",
            "Nex-cKO_11643_16_MOs": "Nex-cKO/Nex-cKO_11643_16_MOs.json",
            "Nex-cKO_18035_4_MOs": "Nex-cKO/Nex-cKO_18035_4_MOs.json",
            "Nex-cKO_18035_3_MOs": "Nex-cKO/Nex-cKO_18035_3_MOs.json",
            "Nex-cKO_18035_8_MOs": "Nex-cKO/Nex-cKO_18035_8_MOs.json",
            "Nex-cKO_11643_17_MOs": "Nex-cKO/Nex-cKO_11643_17_MOs.json",
            "littermate-control_11431_6_SSpu-SSpbfd": "littermate-controls/littermate-control_11431_6_SSpu-SSpbfd.json",
            "Nex-cKO_11431_3_SSpu-SSpn-SSpbfd": "Nex-cKO/Nex-cKO_11431_3_SSpu-SSpn-SSpbfd.json",
            "Nex-cKO_11431_4_SSpn-SSpm": "Nex-cKO/Nex-cKO_11431_4_SSpn-SSpm.json",
        },
    ),
    TracerDataset(
        "doi.org/10.25493/9TMN-64U",
        "67ed565f-4e0a-41ff-ae2c-2a2854017bc3",
        "waxholm",
        {
            "R406_FB": "R406/FB/R406_FB.json",
            "R406_FG": "R406/FG/R406_FG.json",
            "R406_Fe": "R406/Fe/R406_Fe.json",
            "R406_Fr": "R406/Fr/R406_Fr.json",
            "R401_Pha": "R401/Pha/R401_Pha.json",
            "R407_Fr": "R407/Fr/R407_Fr.json",
            "R405_FG": "R405/FG/R405_FG.json",
            "R405_Fr": "R405/Fr/R405_Fr.json",
            "R411_BDA": "R411/BDA/R411_BDA.json",
            "R411_Fe": "R411/Fe/R411_Fe.json",
            "R411_Fr": "R411/Fr/R411_Fr.json",
            "R412_BDA": "R412/BDA/R412_BDA.json",
            "R412_Fr": "R412/Fr/R412_Fr.json",
            "R413_BDA": "R413/BDA/R413_BDA.json",
            "R413_Fe": "R413/Fe/R413_Fe.json",
            "R413_Fr": "R413/Fr/R413_Fr.json",
            "R402_BDA": "R402/BDA/R402_BDA.json",
            "R403_BDA": "R403/BDA/R403_BDA.json",
            "R409_Fr": "R409/Fr/R409_Fr.json",
            "R410_Fr": "R410/Fr/R410_Fr.json",
            "R412_Fe": "R412/Fe/R412_Fe.json",
        },
    ),
    TracerDataset(
        "doi.org/10.25493/GDYP-B1B",
        "b228e91c-4da1-4c90-966a-c8177ea1d856",
        "allenccfv3",
        {
            "139426984_Caudoputamen": "139426984/139426984_Caudoputamen.json",
            "139426984_PontineNuclei": "139426984/139426984_PontineNuclei.json",
            "139426984_SuperiorColliculus": "139426984/139426984_SuperiorColliculus.json",
            "139426984_Thalamus": "139426984/139426984_Thalamus.json",
            "100141599_Caudoputamen": "100141599/100141599_Caudoputamen.json",
            "100141599_PontineNuclei": "100141599/100141599_PontineNuclei.json",
            "100141599_SuperiorColliculus": "100141599/100141599_SuperiorColliculus.json",
            "100141599_Thalamus": "100141599/100141599_Thalamus.json",
            "114250546_Caudoputamen": "114250546/114250546_Caudoputamen.json",
            "114250546_PontineNuclei": "114250546/114250546_PontineNuclei.json",
            "114250546_SuperiorColliculus": "114250546/114250546_SuperiorColliculus.json",
            "114250546_Thalamus": "114250546/114250546_Thalamus.json",
            "157062358_Caudoputamen": "157062358/157062358_Caudoputamen.json",
            "157062358_PontineNuclei": "157062358/157062358_PontineNuclei.json",
            "157062358_SuperiorColliculus": "157062358/157062358_SuperiorColliculus.json",
            "157062358_Thalamus": "157062358/157062358_Thalamus.json",
            "100149109_Caudoputamen": "100149109/100149109_Caudoputamen.json",
            "100149109_PontineNuclei": "100149109/100149109_PontineNuclei.json",
            "100149109_SuperiorColliculus": "100149109/100149109_SuperiorColliculus.json",
            "100149109_Thalamus": "100149109/100149109_Thalamus.json",
            "146858006_Caudoputamen": "146858006/146858006_Caudoputamen.json",
            "146858006_PontineNuclei": "146858006/146858006_PontineNuclei.json",
            "146858006_SuperiorColliculus": "146858006/146858006_SuperiorColliculus.json",
            "146858006_Thalamus": "146858006/146858006_Thalamus.json",
            "100141780_Caudoputamen": "100141780/100141780_Caudoputamen.json",
            "100141780_PontineNuclei": "100141780/100141780_PontineNuclei.json",
            "100141780_SuperiorColliculus": "100141780/100141780_SuperiorColliculus.json",
            "100141780_Thalamus": "100141780/100141780_Thalamus.json",
            "127084296_Caudoputamen": "127084296/127084296_Caudoputamen.json",
            "127084296_PontineNuclei": "127084296/127084296_PontineNuclei.json",
            "127084296_SuperiorColliculus": "127084296/127084296_SuperiorColliculus.json",
            "127084296_Thalamus": "127084296/127084296_Thalamus.json",
            "272697944_Caudoputamen": "272697944/272697944_Caudoputamen.json",
            "272697944_PontineNuclei": "272697944/272697944_PontineNuclei.json",
            "272697944_SuperiorColliculus": "272697944/272697944_SuperiorColliculus.json",
            "272697944_Thalamus": "272697944/272697944_Thalamus.json",
            "100141473_Caudoputamen": "100141473/100141473_Caudoputamen.json",
            "100141473_PontineNuclei": "100141473/100141473_PontineNuclei.json",
            "100141473_SuperiorColliculus": "100141473/100141473_SuperiorColliculus.json",
            "100141473_Thalamus": "100141473/100141473_Thalamus.json",
            "126907302_Caudoputamen": "126907302/126907302_Caudoputamen.json",
            "126907302_PontineNuclei": "126907302/126907302_PontineNuclei.json",
            "126907302_SuperiorColliculus": "126907302/126907302_SuperiorColliculus.json",
            "126907302_Thalamus": "126907302/126907302_Thalamus.json",
            "127866392_Caudoputamen": "127866392/127866392_Caudoputamen.json",
            "127866392_PontineNuclei": "127866392/127866392_PontineNuclei.json",
            "127866392_SuperiorColliculus": "127866392/127866392_SuperiorColliculus.json",
            "127866392_Thalamus": "127866392/127866392_Thalamus.json",
            "114292355_Caudoputamen": "114292355/114292355_Caudoputamen.json",
            "114292355_PontineNuclei": "114292355/114292355_PontineNuclei.json",
            "114292355_SuperiorColliculus": "114292355/114292355_SuperiorColliculus.json",
            "114292355_Thalamus": "114292355/114292355_Thalamus.json",
            "100149969_Caudoputamen": "100149969/100149969_Caudoputamen.json",
            "100149969_PontineNuclei": "100149969/100149969_PontineNuclei.json",
            "100149969_SuperiorColliculus": "100149969/100149969_SuperiorColliculus.json",
            "100149969_Thalamus": "100149969/100149969_Thalamus.json",
            "114290938_Caudoputamen": "114290938/114290938_Caudoputamen.json",
            "114290938_PontineNuclei": "114290938/114290938_PontineNuclei.json",
            "114290938_SuperiorColliculus": "114290938/114290938_SuperiorColliculus.json",
            "114290938_Thalamus": "114290938/114290938_Thalamus.json",
            "157654817_Caudoputamen": "157654817/157654817_Caudoputamen.json",
            "157654817_PontineNuclei": "157654817/157654817_PontineNuclei.json",
            "157654817_SuperiorColliculus": "157654817/157654817_SuperiorColliculus.json",
            "157654817_Thalamus": "157654817/157654817_Thalamus.json",
            "112373124_Caudoputamen": "112373124/112373124_Caudoputamen.json",
            "112373124_PontineNuclei": "112373124/112373124_PontineNuclei.json",
            "112373124_SuperiorColliculus": "112373124/112373124_SuperiorColliculus.json",
            "112373124_Thalamus": "112373124/112373124_Thalamus.json",
            "126908007_Caudoputamen": "126908007/126908007_Caudoputamen.json",
            "126908007_PontineNuclei": "126908007/126908007_PontineNuclei.json",
            "126908007_SuperiorColliculus": "126908007/126908007_SuperiorColliculus.json",
            "126908007_Thalamus": "126908007/126908007_Thalamus.json",
            "100141495_Caudoputamen": "100141495/100141495_Caudoputamen.json",
            "100141495_PontineNuclei": "100141495/100141495_PontineNuclei.json",
            "100141495_SuperiorColliculus": "100141495/100141495_SuperiorColliculus.json",
            "100141495_Thalamus": "100141495/100141495_Thalamus.json",
            "112229814_Caudoputamen": "112229814/112229814_Caudoputamen.json",
            "112229814_PontineNuclei": "112229814/112229814_PontineNuclei.json",
            "112229814_SuperiorColliculus": "112229814/112229814_SuperiorColliculus.json",
            "112229814_Thalamus": "112229814/112229814_Thalamus.json",
            "100141219_Caudoputamen": "100141219/100141219_Caudoputamen.json",
            "100141219_PontineNuclei": "100141219/100141219_PontineNuclei.json",
            "100141219_SuperiorColliculus": "100141219/100141219_SuperiorColliculus.json",
            "100141219_Thalamus": "100141219/100141219_Thalamus.json",
            "100147853_Caudoputamen": "100147853/100147853_Caudoputamen.json",
            "100147853_PontineNuclei": "100147853/100147853_PontineNuclei.json",
            "100147853_SuperiorColliculus": "100147853/100147853_SuperiorColliculus.json",
            "100147853_Thalamus": "100147853/100147853_Thalamus.json",
            "113887162_Caudoputamen": "113887162/113887162_Caudoputamen.json",
            "113887162_PontineNuclei": "113887162/113887162_PontineNuclei.json",
            "113887162_SuperiorColliculus": "113887162/113887162_SuperiorColliculus.json",
            "113887162_Thalamus": "113887162/113887162_Thalamus.json",
            "180296424_Caudoputamen": "180296424/180296424_Caudoputamen.json",
            "180296424_PontineNuclei": "180296424/180296424_PontineNuclei.json",
            "180296424_SuperiorColliculus": "180296424/180296424_SuperiorColliculus.json",
            "180296424_Thalamus": "180296424/180296424_Thalamus.json",
            "272782668_Caudoputamen": "272782668/272782668_Caudoputamen.json",
            "272782668_PontineNuclei": "272782668/272782668_PontineNuclei.json",
            "272782668_SuperiorColliculus": "272782668/272782668_SuperiorColliculus.json",
            "272782668_Thalamus": "272782668/272782668_Thalamus.json",
            "307320960_Caudoputamen": "307320960/307320960_Caudoputamen.json",
            "307320960_PontineNuclei": "307320960/307320960_PontineNuclei.json",
            "307320960_SuperiorColliculus": "307320960/307320960_SuperiorColliculus.json",
            "307320960_Thalamus": "307320960/307320960_Thalamus.json",
            "112229103_Caudoputamen": "112229103/112229103_Caudoputamen.json",
            "112229103_PontineNuclei": "112229103/112229103_PontineNuclei.json",
            "112229103_SuperiorColliculus": "112229103/112229103_SuperiorColliculus.json",
            "112229103_Thalamus": "112229103/112229103_Thalamus.json",
            "100140949_Caudoputamen": "100140949/100140949_Caudoputamen.json",
            "100140949_PontineNuclei": "100140949/100140949_PontineNuclei.json",
            "100140949_SuperiorColliculus": "100140949/100140949_SuperiorColliculus.json",
            "100140949_Thalamus": "100140949/100140949_Thalamus.json",
            "100148142_Caudoputamen": "100148142/100148142_Caudoputamen.json",
            "100148142_PontineNuclei": "100148142/100148142_PontineNuclei.json",
            "100148142_SuperiorColliculus": "100148142/100148142_SuperiorColliculus.json",
            "100148142_Thalamus": "100148142/100148142_Thalamus.json",
            "112952510_Caudoputamen": "112952510/112952510_Caudoputamen.json",
            "112952510_PontineNuclei": "112952510/112952510_PontineNuclei.json",
            "112952510_SuperiorColliculus": "112952510/112952510_SuperiorColliculus.json",
            "112952510_Thalamus": "112952510/112952510_Thalamus.json",
            "141602484_Caudoputamen": "141602484/141602484_Caudoputamen.json",
            "141602484_PontineNuclei": "141602484/141602484_PontineNuclei.json",
            "141602484_SuperiorColliculus": "141602484/141602484_SuperiorColliculus.json",
            "141602484_Thalamus": "141602484/141602484_Thalamus.json",
            "141603190_Caudoputamen": "141603190/141603190_Caudoputamen.json",
            "141603190_PontineNuclei": "141603190/141603190_PontineNuclei.json",
            "141603190_SuperiorColliculus": "141603190/141603190_SuperiorColliculus.json",
            "141603190_Thalamus": "141603190/141603190_Thalamus.json",
            "585025284_Caudoputamen": "585025284/585025284_Caudoputamen.json",
            "585025284_PontineNuclei": "585025284/585025284_PontineNuclei.json",
            "585025284_SuperiorColliculus": "585025284/585025284_SuperiorColliculus.json",
            "585025284_Thalamus": "585025284/585025284_Thalamus.json",
            "117298988_Caudoputamen": "117298988/117298988_Caudoputamen.json",
            "117298988_PontineNuclei": "117298988/117298988_PontineNuclei.json",
            "117298988_SuperiorColliculus": "117298988/117298988_SuperiorColliculus.json",
            "117298988_Thalamus": "117298988/117298988_Thalamus.json",
            "174360333_Caudoputamen": "174360333/174360333_Caudoputamen.json",
            "174360333_PontineNuclei": "174360333/174360333_PontineNuclei.json",
            "174360333_SuperiorColliculus": "174360333/174360333_SuperiorColliculus.json",
            "174360333_Thalamus": "174360333/174360333_Thalamus.json",
        },
    ),
]

for _ds in tracer_datasets:
    mapping_list.append(
        Mapping(
            uuid=_ds.doi,
            uuid_aliases=[_ds.dsv_uuid],
            base=f"https://data-proxy.ebrains.eu/api/v1/buckets/d-{_ds.dsv_uuid}/",
            paths=list(_ds.files.values()),
            path_alias_mapping=_ds.files,
            use_wf={
                "default": WfEnum.NUTIL_JSON,
                NUTIL_PARAM_KEY: NutilParam(space=_ds.space),
                DATUM_FMT_KEY: {
                    "modality": "tracer"
                },
            },
        )
    )


uuid_to_mapping: dict[str, Mapping] = {}
for m in mapping_list:
    uuid_to_mapping[m.uuid] = m
    for alias in m.uuid_aliases:
        uuid_to_mapping[alias] = m

MappingFactory = Callable[[str, str], Mapping|None]

class BigBrainCorticalPatch:
    SUB_PATTERN = re.compile(r"^sample-s(?P<sample_no>[0-9]{4})-+chunk-(?P<chunk_id>[0-9]{2})$")
    ROOT_ID = "1f7d078d5c0c4bdbebb6a2569dbc7dc2"
    @staticmethod
    def parse(root_id: str, sub_id: str):
        if root_id != BigBrainCorticalPatch.ROOT_ID:
            return None
        
        if matched := BigBrainCorticalPatch.SUB_PATTERN.match(sub_id):

            sample_no = matched.group("sample_no")
            chunk_id = matched.group("chunk_id")
            tsv_path = f"derivatives/cells/sub-01/micr/sub-01_sample-s{sample_no}_chunk-{chunk_id}_CellInstances.tsv"
            return Mapping(
                uuid=root_id,
                base=f"https://gateway.brainatlas.eu/vis-deploy/public/sapi/v3_0/spatial/proxy/ebrains2-t13-layerwise-cortical-celldens/",
                paths=[
                    tsv_path
                ],
                path_alias_mapping={
                    sub_id: tsv_path
                },
                use_wf={
                    "default": WfEnum.TSV,
                    DATUM_FMT_KEY: {
                        "modality": "cell distribution"
                    },
                    GEOMSVC_DATUM_NS: {
                        "passthrough": [
                            {
                                "id": f"{root_id}--{sub_id}-stacked",
                                "modality": "bright field + layer segmentation",
                                "format": "collection",
                                "urls": [
                                    {
                                        "protocol": "neuroglancer-precomputed",
                                        "id": f"{root_id}--{sub_id}-bright-field",
                                        "label": "bright field",
                                        "modality": "bright field",
                                        "format": "multiresVolume",
                                        "path": f"https://tiamat-webservice.apps.prod-jsccloud.ebrains.eu/precomputed/proxy/ebrains2-t13-layerwise-cortical-celldens/sourcedata/raw/sub-01/micr/sub-01_sample-s{sample_no}_chunk-{chunk_id}_BF.png",
                                        "protocol": "neuroglancer-precomputed"
                                    },
                                    {
                                        
                                        "protocol": "neuroglancer-precomputed",
                                        "id": f"{root_id}--{sub_id}-dseg",
                                        "label": "bright field",
                                        "modality": "layer segmentation",
                                        "format": "multiresVolume",
                                        "path": f"https://tiamat-webservice.apps.prod-jsccloud.ebrains.eu/precomputed/proxy/ebrains2-t13-layerwise-cortical-celldens/derivatives/layermaps/sub-01/micr/sub-01_sample-s{sample_no}_chunk-{chunk_id}_dseg.png",
                                        "protocol": "neuroglancer-precomputed"
                                    }
                                    
                                ]
                            }
                        ]
                    }
                }
            )
        return None

mapping_factories: list[MappingFactory] = [
    BigBrainCorticalPatch.parse
]
