from uuid import UUID

from .base_model import BaseModel


class TestingCreateRelatedUnit(BaseModel):
    related_unit_create: "TestingCreateRelatedUnitRelatedUnitCreate"


class TestingCreateRelatedUnitRelatedUnitCreate(BaseModel):
    uuid: UUID


TestingCreateRelatedUnit.update_forward_refs()
TestingCreateRelatedUnitRelatedUnitCreate.update_forward_refs()
