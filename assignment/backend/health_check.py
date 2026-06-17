class HealthCheck(Base):

    __tablename__="health_checks"

    id

    url_id

    status_code

    response_time

    timestamp