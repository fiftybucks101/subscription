from sqlalchemy import text
from sqlalchemy.orm import Session


def check_database_connection(db: Session) -> None:
    """
    Execute a simple query to check database connectivity.
    """

    db.execute(text("SELECT 1"))