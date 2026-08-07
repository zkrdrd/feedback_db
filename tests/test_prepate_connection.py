from pathlib import Path

import pytest

from psql.connection.prepare_connection import PrepareConnection


class TestParseJson:

    def test_pase_json(self):
        pc = PrepareConnection()
        pc.parse_json(
            Path(__file__).resolve().parent
            / ".."
            / "helpers"
            / "database_connection.json"
        )
        assert (
            pc.user == "psql_user"
            and pc.password == "psql_password"
            and pc.database == "psql_db_name"
            and pc.host == "psql_host"
            and pc.port == 5432
            and pc.pool_size == 10
            and pc.max_overflow == 20
            and pc.pool_timeout == 30
            and pc.pool_recycle == 1800
        )


class TestSetter:
    @pytest.mark.parametrize(
        "value",
        [None, "", PrepareConnection],
    )
    def test_user_setter_raise(self, value):
        pc = PrepareConnection()
        with pytest.raises(ValueError):
            pc.user = value

    @pytest.mark.parametrize(
        "value",
        [None, "", PrepareConnection],
    )
    def test_password_setter_raise(self, value):
        pc = PrepareConnection()
        with pytest.raises(ValueError):
            pc.password = value

    @pytest.mark.parametrize(
        "value",
        [None, "", PrepareConnection],
    )
    def test_database_setter_raise(self, value):
        pc = PrepareConnection()
        with pytest.raises(ValueError):
            pc.database = value

    @pytest.mark.parametrize(
        "value",
        [None, "", PrepareConnection],
    )
    def test_host_setter_raise(self, value):
        pc = PrepareConnection()
        with pytest.raises(ValueError):
            pc.host = value

    @pytest.mark.parametrize(
        "value",
        [None, -1, 0, PrepareConnection],
    )
    def test_port_setter_raise(self, value):
        pc = PrepareConnection()
        with pytest.raises(ValueError):
            pc.port = value

    @pytest.mark.parametrize(
        "value",
        [None, -1, 0, PrepareConnection],
    )
    def test_pool_size_setter_raise(self, value):
        pc = PrepareConnection()
        with pytest.raises(ValueError):
            pc.pool_size = value

    @pytest.mark.parametrize(
        "value",
        [None, -1, 0, PrepareConnection],
    )
    def test_max_overflow_setter_raise(self, value):
        pc = PrepareConnection()
        with pytest.raises(ValueError):
            pc.max_overflow = value

    @pytest.mark.parametrize(
        "value",
        [None, -1, 0, PrepareConnection],
    )
    def test_min_pool_timeout_setter_raise(self, value):
        pc = PrepareConnection()
        with pytest.raises(ValueError):
            pc.pool_timeout = value

    @pytest.mark.parametrize(
        "value",
        [None, -1, 0, PrepareConnection],
    )
    def test_min_pool_recycle_setter_raise(self, value):
        pc = PrepareConnection()
        with pytest.raises(ValueError):
            pc.pool_recycle = value
