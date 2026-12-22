"""입력 검증 — DB 칸보다 긴 값·범위를 벗어난 좌표가 저장까지 가던 것(2026-12-22 점검)."""
import pytest
from pydantic import ValidationError

from app.schemas.complaint import ComplaintCreate, ComplaintUpdate
from app.schemas.order import SingleOrderCreate, valid_coords
from app.schemas.user import UserUpdate

ORDER = {"customer_name": "가", "customer_phone": "0", "delivery_address": "나", "dong": "경안동"}
COMPLAINT = {"customer_name": "가", "customer_phone": "0", "content": "늦음"}


@pytest.mark.parametrize("model,data", [
    (ComplaintCreate, {**COMPLAINT, "channel": "a" * 21}),
    (ComplaintCreate, {**COMPLAINT, "content": ""}),
    (ComplaintCreate, {**COMPLAINT, "customer_name": "가" * 51}),
    (ComplaintUpdate, {"status": "a" * 21}),
    (ComplaintUpdate, {"result_channel": "a" * 21}),
    (SingleOrderCreate, {**ORDER, "lat": 91, "lng": 127}),
    (SingleOrderCreate, {**ORDER, "lat": 37, "lng": 181}),
    (UserUpdate, {"name": "가" * 51}),
])
def test_bad_values_are_rejected(model, data):
    with pytest.raises(ValidationError):
        model(**data)


def test_normal_values_pass():
    assert ComplaintCreate(**COMPLAINT).channel == "phone"
    assert ComplaintUpdate(status="resolved", result_channel="visit").status == "resolved"
    assert SingleOrderCreate(**ORDER, lat=37.41, lng=127.25).lat == 37.41
    assert UserUpdate(name="가나다").name == "가나다"


@pytest.mark.parametrize("lat,lng,want", [
    ("37.41", 127.25, (37.41, 127.25)), (None, 127, None), ("", "", None), (0, 0, None),
    ("가", 127, None), (91, 127, None), (float("nan"), 127, None),
])
def test_batch_row_coords(lat, lng, want):
    assert valid_coords(lat, lng) == want
