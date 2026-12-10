
from datetime import datetime

from sqlalchemy import (
    BigInteger,
    Integer,
    String,
    Text,
    DateTime,
    ForeignKey,
)
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func

from app.database.connection import Base


class Finding(Base):
    __tablename__ = "findings"

    id: Mapped[int] = mapped_column(
        BigInteger, primary_key=True, autoincrement=True
    )

    agent_execution_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("agent_executions.id", ondelete="CASCADE"),
        nullable=False
    )

    file_path: Mapped[str] = mapped_column(
        Text, nullable=False
    )

    line_number: Mapped[int | None] = mapped_column(
        Integer, nullable=True
    )

    end_line_number: Mapped[int | None] = mapped_column(
        Integer, nullable=True
    )

    severity: Mapped[str | None] = mapped_column(
        String(20), nullable=True
    )

    category: Mapped[str | None] = mapped_column(
        String(50), nullable=True
    )

    title: Mapped[str | None] = mapped_column(
        String(255), nullable=True
    )

    description: Mapped[str | None] = mapped_column(
        Text, nullable=True
    )

    recommendation: Mapped[str | None] = mapped_column(
        Text, nullable=True
    )

    fingerprint: Mapped[str | None] = mapped_column(
        String(255), nullable=True
    )

    status: Mapped[str | None] = mapped_column(
        String(30), nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.current_timestamp()
    )
