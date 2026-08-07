import json

from psql.connection.validate_field import ValidatedField
from psql.data_model.connection_atributes_model import ConnectionAtributesModel


class PrepareConnection:
    user: str = ValidatedField(str)
    password: str = ValidatedField(str)
    database: str = ValidatedField(str)
    host: str = ValidatedField(str)
    port: int = ValidatedField(int)
    pool_size: int = ValidatedField(int)
    max_overflow: int = ValidatedField(int)
    pool_timeout: int = ValidatedField(int)
    pool_recycle: int = ValidatedField(int)

    def _read_json(self, file_path: str) -> dict:
        """Read and parse JSON file

        Args:
            file_path (str): Path to file.

        Returns:
            dict: Parsed JSON-object.

        Raises:
            FileNotFoundError: File not found.
            PermissionError: Permision denied.
            ValueError: File is empty or contains incorrect JSON.
            OSError: Another system errors.
        """
        try:
            with open(file_path, "r", encoding="utf-8") as file:
                # Проверяем, не пустой ли файл (прочитаем первый символ)
                first_char = file.read(1)
                if not first_char:
                    raise ValueError(f"File `{file_path}` is empty")
                # Возвращаемся в начало и читаем весь JSON
                file.seek(0)
                data = json.load(file)
                return data
        except FileNotFoundError as e:
            raise FileNotFoundError(
                f"Error: The specified file '{file_path}' does not exist."
            ) from e
        except PermissionError as e:
            raise PermissionError(
                f"Error: You do not have permissions to read file '{file_path}'."
            ) from e
        except json.JSONDecodeError as e:
            raise ValueError(
                f"Error: File '{file_path}' contains malformed JSON. {e.msg} at line {e.lineno}, column {e.colno}"
            ) from e
        except OSError as e:
            raise OSError(f"System error while reading file '{file_path}': {e}") from e

    def parse_json(self, file_path: str):
        """Parse JSON data

        Args:
            data (str | dict): JSON data
        """
        data = self._read_json(file_path)
        print(data)
        self.user = data[ConnectionAtributesModel.user]
        self.password = data[ConnectionAtributesModel.password]
        self.database = data[ConnectionAtributesModel.database]
        self.host = data[ConnectionAtributesModel.host]
        self.port = data[ConnectionAtributesModel.port]
        self.pool_size = data[ConnectionAtributesModel.pool_size]
        self.max_overflow = data[ConnectionAtributesModel.max_overflow]
        self.pool_timeout = data[ConnectionAtributesModel.pool_timeout]
        self.pool_recycle = data[ConnectionAtributesModel.pool_recycle]
