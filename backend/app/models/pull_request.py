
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


class PullRequest(Base):
    __tablename__ = "pull_requests"

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True
    )

    repository_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("repositories.id", ondelete="CASCADE"),
        nullable=False
    )

    github_pr_number: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    title: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    state: Mapped[str | None] = mapped_column(
        String(30),
        default="open"
    )

    source_branch: Mapped[str | None] = mapped_column(
        String(255)
    )

    target_branch: Mapped[str | None] = mapped_column(
        String(255)
    )

    author: Mapped[str | None] = mapped_column(
        String(255)
    )

    github_url: Mapped[str | None] = mapped_column(
        Text
    )

    created_at: Mapped[DateTime] = mapped_column(
        DateTime,
        server_default=func.current_timestamp()
    )

    updated_at: Mapped[DateTime] = mapped_column(
        DateTime,
        server_default=func.current_timestamp(),
        onupdate=func.current_timestamp()
    )
