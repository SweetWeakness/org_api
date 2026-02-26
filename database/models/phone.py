from __future__ import annotations

from sqlalchemy import ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.models.base import Base, TimestampMixin


class OrganizationPhone(Base, TimestampMixin):
    __tablename__ = "organization_phones"

    id: Mapped[int] = mapped_column(primary_key=True)

    organization_id: Mapped[int] = mapped_column(
        ForeignKey("organizations.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    phone: Mapped[str] = mapped_column(String(50), nullable=False)

    organization = relationship("Organization", back_populates="phones")

    __table_args__ = (
        UniqueConstraint("organization_id", "phone", name="uq_org_phone"),
    )
