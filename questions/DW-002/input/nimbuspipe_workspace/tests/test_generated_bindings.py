from nimbuspipe._generated.binding_index import rows_for_family


def test_routing_binding_rows_have_dispatch_ids():
    rows = rows_for_family("routing")
    assert {row["binding"] for row in rows} >= {"np_route_submit", "np_route_status"}
