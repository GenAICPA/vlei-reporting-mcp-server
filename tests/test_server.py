import pytest
from vlei_reporting_mcp.server import verify_presentation

def test_verify_presentation_connection():
    """Tests that the server can connect to the testnet.

    This test does not check for a valid presentation, but rather that the
    server can successfully communicate with the testnet.
    """
    # We expect a 400-level error since we're not sending a valid presentation.
    # A successful connection will return a JSON response with an error message.
    with pytest.raises(Exception) as excinfo:
        verify_presentation({})

    # Check that the error message contains a 400-level status code.
    assert "400" in str(excinfo.value)
