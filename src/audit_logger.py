from src.database import engine


def log_step(step_name):

    query = f"""
    INSERT INTO audit_trail
    (
        pipeline_step,
        status
    )
    VALUES
    (
        '{step_name}',
        'SUCCESS'
    );
    """

    with engine.begin() as conn:
        conn.exec_driver_sql(query)