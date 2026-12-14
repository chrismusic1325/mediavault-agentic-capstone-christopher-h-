from scripts.prove_mcp import verify

def test_real_protocol_and_persistence(tmp_path):
    result=verify(tmp_path)
    assert result['checks']==9
    assert any(a['status']=='denied_or_invalid' for a in result['audit'])
