"""
A service that fails to start has no phraseRunner, scriptRunner or mediator. The graphical front ends must report the
original error instead of going on to fail on one of those (discussion #1318).
"""
from unittest.mock import MagicMock

import pytest

import autokey.gtkapp
import autokey.qtapp
from autokey.autokey_app import AutokeyApplication


@pytest.mark.parametrize("front_end", [autokey.gtkapp.Application, autokey.qtapp.Application])
def test_initialise_raises_the_service_start_error(front_end):
    app = front_end.__new__(front_end)
    app.serviceError = RuntimeError("Object does not exist at path")

    with pytest.raises(RuntimeError, match="Object does not exist"):
        app.initialise()


def test_failed_service_start_is_recorded():
    app = AutokeyApplication.__new__(AutokeyApplication)
    app.service = MagicMock()
    error = RuntimeError("boom")
    app.service.start.side_effect = error

    app._AutokeyApplication__try_start_service()

    assert app.serviceError is error
    assert app.serviceDisabled
