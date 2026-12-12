"""Only publish cleaned metadata when every complex row has a verified result."""

import json
from types import SimpleNamespace
from unittest.mock import Mock

import pyarrow as pa
import pyarrow.parquet as pq
import pytest
from tenacity import stop_after_attempt, wait_none

from invisible_research.processing import author_names_llm as authors


def response(data):
    calls = []
    if data is not None:
        function = SimpleNamespace(name="parse_authors", arguments=json.dumps(data))
        calls.append(SimpleNamespace(function=function))
    message = SimpleNamespace(tool_calls=calls)
    return SimpleNamespace(choices=[SimpleNamespace(message=message)])


@pytest.fixture
def pipeline(tmp_path, monkeypatch):
    source = tmp_path / "processed" / "creator_sample.parquet"
    source.parent.mkdir()
    pq.write_table(pa.table({"creator": ["A & B", "C & D"]}), source)
    client = Mock()
    monkeypatch.setattr(authors, "get_client", lambda: client)
    monkeypatch.setattr(authors, "resolve_data_root", lambda: tmp_path)
    monkeypatch.setattr(authors.call_llm.retry, "stop", stop_after_attempt(1))
    monkeypatch.setattr(authors.call_llm.retry, "wait", wait_none())
    return client.chat.completions.create, tmp_path / "derived" / "creator_sample_clean_v2.parquet"


@pytest.mark.parametrize("bad", [
    response(None), response({}), response({"authors_original": "A"}),
    response({"authors_original": [], "affiliations": [42]}), TimeoutError(),
])
def test_unverified_row_preserves_previous_output_and_checks_remaining_rows(pipeline, bad):
    create, target = pipeline
    target.parent.mkdir()
    target.write_bytes(b"previous output")
    create.side_effect = [bad, response({"authors_original": ["C", "D"]})]

    with pytest.raises(RuntimeError, match=r"Unverified.*\[0\]"):
        authors.main()

    assert create.call_count == 2
    assert target.read_bytes() == b"previous output"


def test_valid_empty_and_legacy_authors_can_be_published(pipeline):
    create, target = pipeline
    create.side_effect = [
        response({"authors_original": [], "affiliations": ["Institute"]}),
        response({"authors": ["C", "D"]}),
    ]
    authors.main()
    result = pq.read_table(target).to_pydict()
    assert result["authors_clean"] == ["", "C; D"]
    assert result["affiliations"] == [["Institute"], []]
