from typing import Optional
from pathlib import Path
from pydantic import BaseModel, ConfigDict
from patito import Model, Field  # type: ignore
import polars as pl
from validations.polars import validate_no_blank_strings
from utils.ddl_generator import model_to_ddl
from globi_interactions.globi_interactions_config import GlobiInteractionsConfig
from config.config import Config


class GlobiInteractionsDownloadedFiles(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)
    globi_interactions_tsv_gz: bytes | Path


class GlobiInteractionsTransformedFiles(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)
    globi_interactions_tsv_gz: pl.DataFrame


class GlobiInteractionsModel(Model):
    sourceTaxonId: str = Field(None, alias="source_taxon_id")
    sourceTaxonIds: Optional[str] = Field(None, alias="source_taxon_ids")
    sourceTaxonName: str = Field(None, alias="source_taxon_name")
    sourceTaxonRank: Optional[str] = Field(None, alias="source_taxon_rank")
    sourceTaxonPathNames: Optional[str] = Field(None, alias="source_taxon_path_names")
    sourceTaxonPathIds: Optional[str] = Field(None, alias="source_taxon_path_ids")
    sourceTaxonPathRankNames: Optional[str] = Field(None, alias="source_taxon_path_rank_names")
    sourceTaxonSpeciesName: Optional[str] = Field(None, alias="source_taxon_species_name")
    sourceTaxonSpeciesId: Optional[str] = Field(None, alias="source_taxon_species_id")
    sourceTaxonSubgenusName: Optional[str] = Field(None, alias="source_taxon_subgenus_name")
    sourceTaxonSubgenusId: Optional[str] = Field(None, alias="source_taxon_subgenus_id")
    sourceTaxonGenusName: Optional[str] = Field(None, alias="source_taxon_genus_name")
    sourceTaxonGenusId: Optional[str] = Field(None, alias="source_taxon_genus_id")
    sourceTaxonFamilyName: Optional[str] = Field(None, alias="source_taxon_family_name")
    sourceTaxonFamilyId: Optional[str] = Field(None, alias="source_taxon_family_id")
    sourceTaxonOrderName: Optional[str] = Field(None, alias="source_taxon_order_name")
    sourceTaxonOrderId: Optional[str] = Field(None, alias="source_taxon_order_id")
    sourceTaxonClassName: Optional[str] = Field(None, alias="source_taxon_class_name")
    sourceTaxonClassId: Optional[str] = Field(None, alias="source_taxon_class_id")
    sourceTaxonPhylumName: Optional[str] = Field(None, alias="source_taxon_phylum_name")
    sourceTaxonPhylumId: Optional[str] = Field(None, alias="source_taxon_phylum_id")
    sourceTaxonKingdomName: Optional[str] = Field(None, alias="source_taxon_kingdom_name")
    sourceTaxonKingdomId: Optional[str] = Field(None, alias="source_taxon_kingdom_id")
    sourceId: Optional[str] = Field(None, alias="source_id")
    sourceOccurrenceId: Optional[str] = Field(None, alias="source_occurrence_id")
    sourceInstitutionCode: Optional[str] = Field(None, alias="source_institution_code")
    sourceCollectionCode: Optional[str] = Field(None, alias="source_collection_code")
    sourceCatalogNumber: Optional[str] = Field(None, alias="source_catalog_number")
    sourceBasisOfRecordId: Optional[str] = Field(None, alias="source_basis_of_record_id")
    sourceBasisOfRecordName: Optional[str] = Field(None, alias="source_basis_of_record_name")
    sourceLifeStageId: Optional[str] = Field(None, alias="source_life_stage_id")
    sourceLifeStageName: Optional[str] = Field(None, alias="source_life_stage_name")
    sourceBodyPartId: Optional[str] = Field(None, alias="source_body_part_id")
    sourceBodyPartName: Optional[str] = Field(None, alias="source_body_part_name")
    sourcePhysiologicalStateId: Optional[str] = Field(None, alias="source_physiological_state_id")
    sourcePhysiologicalStateName: Optional[str] = Field(None, alias="source_physiological_state_name")
    sourceSexId: Optional[str] = Field(None, alias="source_sex_id")
    sourceSexName: Optional[str] = Field(None, alias="source_sex_name")
    interactionTypeName: str = Field(None, alias="interaction_type_name")
    interactionTypeId: str = Field(None, alias="interaction_type_id")
    targetTaxonId: str = Field(None, alias="target_taxon_id")
    targetTaxonIds: Optional[str] = Field(None, alias="target_taxon_ids")
    targetTaxonName: str = Field(None, alias="target_taxon_name")
    targetTaxonRank: Optional[str] = Field(None, alias="target_taxon_rank")
    targetTaxonPathNames: Optional[str] = Field(None, alias="target_taxon_path_names")
    targetTaxonPathIds: Optional[str] = Field(None, alias="target_taxon_path_ids")
    targetTaxonPathRankNames: Optional[str] = Field(None, alias="target_taxon_path_rank_names")
    targetTaxonSpeciesName: Optional[str] = Field(None, alias="target_taxon_species_name")
    targetTaxonSpeciesId: Optional[str] = Field(None, alias="target_taxon_species_id")
    targetTaxonSubgenusName: Optional[str] = Field(None, alias="target_taxon_subgenus_name")
    targetTaxonSubgenusId: Optional[str] = Field(None, alias="target_taxon_subgenus_id")
    targetTaxonGenusName: Optional[str] = Field(None, alias="target_taxon_genus_name")
    targetTaxonGenusId: Optional[str] = Field(None, alias="target_taxon_genus_id")
    targetTaxonFamilyName: Optional[str] = Field(None, alias="target_taxon_family_name")
    targetTaxonFamilyId: Optional[str] = Field(None, alias="target_taxon_family_id")
    targetTaxonOrderName: Optional[str] = Field(None, alias="target_taxon_order_name")
    targetTaxonOrderId: Optional[str] = Field(None, alias="target_taxon_order_id")
    targetTaxonClassName: Optional[str] = Field(None, alias="target_taxon_class_name")
    targetTaxonClassId: Optional[str] = Field(None, alias="target_taxon_class_id")
    targetTaxonPhylumName: Optional[str] = Field(None, alias="target_taxon_phylum_name")
    targetTaxonPhylumId: Optional[str] = Field(None, alias="target_taxon_phylum_id")
    targetTaxonKingdomName: Optional[str] = Field(None, alias="target_taxon_kingdom_name")
    targetTaxonKingdomId: Optional[str] = Field(None, alias="target_taxon_kingdom_id")
    targetId: Optional[str] = Field(None, alias="target_id")
    targetOccurrenceId: Optional[str] = Field(None, alias="target_occurrence_id")
    targetInstitutionCode: Optional[str] = Field(None, alias="target_institution_code")
    targetCollectionCode: Optional[str] = Field(None, alias="target_collection_code")
    targetCatalogNumber: Optional[str] = Field(None, alias="target_catalog_number")
    targetBasisOfRecordId: Optional[str] = Field(None, alias="target_basis_of_record_id")
    targetBasisOfRecordName: Optional[str] = Field(None, alias="target_basis_of_record_name")
    targetLifeStageId: Optional[str] = Field(None, alias="target_life_stage_id")
    targetLifeStageName: Optional[str] = Field(None, alias="target_life_stage_name")
    targetBodyPartId: Optional[str] = Field(None, alias="target_body_part_id")
    targetBodyPartName: Optional[str] = Field(None, alias="target_body_part_name")
    targetPhysiologicalStateId: Optional[str] = Field(None, alias="target_physiological_state_id")
    targetPhysiologicalStateName: Optional[str] = Field(None, alias="target_physiological_state_name")
    targetSexId: Optional[str] = Field(None, alias="target_sex_id")
    targetSexName: Optional[str] = Field(None, alias="target_sex_name")
    decimalLatitude: Optional[str] = Field(None, alias="decimal_latitude")
    decimalLongitude: Optional[str] = Field(None, alias="decimal_longitude")
    localityId: Optional[str] = Field(None, alias="locality_id")
    localityName: Optional[str] = Field(None, alias="locality_name")
    eventDate: Optional[str] = Field(None, alias="event_date")
    argumentTypeId: str = Field(None, alias="argument_type_id")
    referenceCitation: Optional[str] = Field(None, alias="reference_citation")
    referenceDoi: Optional[str] = Field(None, alias="reference_doi")
    referenceUrl: Optional[str] = Field(None, alias="reference_url")
    sourceCitation: str = Field(None, alias="source_citation")
    sourceNamespace: str = Field(None, alias="source_namespace")
    sourceArchiveURI:str = Field(None, alias="source_archive_uri")
    sourceDOI: Optional[str] = Field(None, alias="source_doi")
    sourceLastSeenAtUnixEpoch: str = Field(None, alias="source_last_seen_at_unix_epoch")


    @staticmethod
    def generate_sql_create_table(config: GlobiInteractionsConfig) -> str:
        return model_to_ddl(GlobiInteractionsModel, config.sql_table_name)

    ###################################################################################################
    # Validations
    ###################################################################################################
    @staticmethod
    def post_validate(df: pl.DataFrame) -> None:
        validate_no_blank_strings(df, "location")

        # TODO: Add more validations


if __name__ == "__main__":
    config = Config()
    sql = GlobiInteractionsModel.generate_sql_create_table(config.globi_interactions)
    path = Path(__file__).parents[0].joinpath("globi_interactions.sql")
    with open(path, 'w', encoding='utf-8') as file:
        file.write(sql)
        print(f"Wrote {path}")
