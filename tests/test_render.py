from src.cli import render_card

def test_render_basic():
    box = render_card('abate', 'to reduce in amount')
    assert '+------------------------------+' in box
    assert 'abate' in box and 'reduce' in box
