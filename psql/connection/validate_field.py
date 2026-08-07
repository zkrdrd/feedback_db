from psql.data_model.checkers import Checkers


class ValidatedField:
    """Дескриптор, выполняющий проверку значения при присваивании."""

    def __init__(self, field_type: type):
        self.field_type = field_type
        self.name = None
        self.private_name: str

    def __set_name__(self, owner, name: str):
        self.name = name
        self.private_name = f"_{name}"

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return getattr(obj, self.private_name, None)

    def __set__(self, obj, value):
        if value is None:
            raise ValueError("Parameter `value` is incorrect")

        if self.field_type is str:
            if not isinstance(value, str):
                raise ValueError("Parameter `value` is incorrect")
            if value == Checkers.empty_str:
                raise ValueError("Parameter `value` is incorrect")
        elif self.field_type is int:
            if not isinstance(value, int):
                raise ValueError("Parameter `value` is incorrect")
            if value <= 0:
                raise ValueError("Parameter `value` is incorrect")
        else:
            raise ValueError("Parameter `value` is incorrect")

        setattr(obj, self.private_name, value)
