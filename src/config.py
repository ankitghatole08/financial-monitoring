DB_CONFIG = {
    "user": "postgres",
    "password": "admin",
    "host": "host.docker.internal",
    "port": "5432",
    "database": "aml_monitoring",
}

RISK_THRESHOLDS = {
    "HIGH": 80,
    "MEDIUM": 50,
}

ANOMALY_CONFIG = {
    "contamination": 0.02,
    "random_state": 42,
}