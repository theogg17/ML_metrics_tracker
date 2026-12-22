import pytest
from ml_metrics_tracker.api import MeliClient, MeliAPIError


class Response:
    status_code = 200
    ok = True
    headers = {}
    def json(self):
        return {"results": [{"id": "MLU123"}]}


class Session:
    def get(self, url, headers, params, timeout):
        assert url == "https://api.mercadolibre.com/sites/MLU/search"
        assert headers["Authorization"] == "Bearer test-token"
        assert params["q"] == "bolsas al vacio"
        return Response()


def test_search_adapter_offline():
    result = MeliClient("test-token", session=Session()).search("bolsas al vacio")
    assert result["results"][0]["id"] == "MLU123"


def test_requires_token():
    with pytest.raises(ValueError):
        MeliClient("")


def test_bad_id_is_rejected():
    with pytest.raises(ValueError):
        MeliClient("test-token").item("MLA123")
