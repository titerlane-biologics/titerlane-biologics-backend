"""Server edition schema."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class EditionRead(BaseModel):
    model_config = ConfigDict(
        populate_by_name=True,
        from_attributes=True,
        json_schema_serialization_defaults_required=True,
    )

    edition: str = Field(
        description="'community' for the open-source server alone, else the extension's edition",
        examples=["community"],
    )
    features: list[str] = Field(
        default_factory=list,
        description="Identifiers of the features that installed extensions provide",
    )
