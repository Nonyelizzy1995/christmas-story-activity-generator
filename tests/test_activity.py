from activity_generator import activity
import pytest
def test_paris(): assert "bonjour" in activity("Paris")
def test_unknown_city():
    with pytest.raises(ValueError): activity("Mars")
