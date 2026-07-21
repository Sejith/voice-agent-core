import logging


def setup_logging() -> None:
    """
    Configure the application logging.
    """

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    )


def get_logger(name: str) -> logging.Logger:
    """
    Return a configured logger instance.

    Args:
        name: Usually __name__.

    Returns:
        logging.Logger
    """
    return logging.getLogger(name)