import logging


def configure_logging(log_level: str = "INFO") -> None:
    """
    Configure application-wide logging.
    """

    logging.basicConfig(
        level=log_level.upper(),
        format=(
            "%(asctime)s | "
            "%(levelname)s | "
            "%(name)s | "
            "%(message)s"
        ),
        datefmt="%Y-%m-%d %H:%M:%S",
        force=True,
    )