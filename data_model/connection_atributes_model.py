"""Класс формата файла json содержащий конфигурацию для подключения к базе даных"""


class ConnectionAtributesModel:
    """Поля файла конфигурации подключения к базе даных формата json"""

    user: str = "user"
    password: str = "password"
    database: str = "database"
    host: str = "host"
    port: int = "port"
    pool_size: int = "pool_size"
    max_overflow: int = "max_overflow"
    pool_timeout: int = "pool_timeout"
    pool_recycle: int = "pool_recycle"
