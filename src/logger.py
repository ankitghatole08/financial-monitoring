import logging

logging.basicConfig(
    filename="logs/aml_monitoring.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger("AML")