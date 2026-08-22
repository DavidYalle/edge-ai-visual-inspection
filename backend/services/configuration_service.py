from sqlalchemy.orm import Session

from database.models.configuration import Configuration


DEFAULT_CONFIG = {
    "max_speed": "100",
    "min_speed": "0",
    "confidence_threshold": "70",
}


def get_all_configurations(db: Session) -> list[Configuration]:
    """
    Devuelve toda la configuración. Si es la primera vez que se
    consulta, crea los valores por defecto.
    """

    existing_keys = {c.key for c in db.query(Configuration).all()}

    for key, value in DEFAULT_CONFIG.items():
        if key not in existing_keys:
            db.add(Configuration(key=key, value=value))

    db.commit()

    return db.query(Configuration).order_by(Configuration.key).all()


def get_configuration(
    db: Session,
    key: str
) -> Configuration | None:
    return db.query(Configuration).filter(Configuration.key == key).first()


def update_configuration(
    db: Session,
    key: str,
    value: str
) -> Configuration | None:
    config = get_configuration(db, key)

    if config is None:
        return None

    config.value = value

    db.commit()
    db.refresh(config)

    return config
