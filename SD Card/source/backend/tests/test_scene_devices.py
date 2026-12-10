from datetime import UTC, datetime, timedelta
from types import SimpleNamespace

import pytest

from luma.scene_devices import SceneDevices
from luma.scene_presence import ScenePresence, evidence
from luma.scene_runtime import SceneRuntime
from test_room import runtime, connect, NOW
from test_scene_runtime import ADDRESS, OBJECTS


def devices(service, room, *, now=NOW + timedelta(hours=2)):
    utcnow = now if callable(now) else lambda: now
    room.utcnow = utcnow
    return SceneDevices(service, room, utcnow=utcnow)


@pytest.mark.asyncio
@pytest.mark.parametrize('services_resolved', [False, True])
async def test_purifier_away_then_arrive_across_bluetooth_handshake(tmp_path, services_resolved):
    service, room, provider, ticks = runtime(tmp_path)
    await connect(room, ticks)
    start = datetime.now(UTC)
    initial_ticks = ticks[0]
    room.utcnow = lambda: start + timedelta(seconds=ticks[0] - initial_ticks)
    bluetooth = SimpleNamespace(scene_presence=ScenePresence(clock=lambda: ticks[0]))
    scenes = SceneRuntime(service, room, bluetooth, clock=lambda: ticks[0], utcnow=room.utcnow)
    service.update_settings({'onboarding_completed': True, 'phone_address': ADDRESS})
    for key, speed in [('away', 3), ('arrive', 1)]:
        choice = next(action for action in scenes.devices.catalog()[0]['actions']
                      if action['action'] == 'speed' and action['value'] == speed)
        scenes.store.edit(key, {'enabled': True, 'automatic': True,
                                'actions': [{k: v for k, v in choice.items() if k != 'label'}]},
                          revision=scenes.store.revision)

    async def observe(second, *, connected, resolved, authorized):
        ticks[0] = initial_ticks + second
        phone = {**OBJECTS['/phone']['org.bluez.Device1'],
                 'Connected': connected, 'ServicesResolved': resolved}
        objects = {**OBJECTS, '/phone': {'org.bluez.Device1': phone}}
        bluetooth.scene_presence.update(ADDRESS, evidence(objects, ADDRESS, authorized=authorized))
        scenes.poll()
        if scenes.job is not None:
            await scenes.job

    try:
        await observe(0, connected=True, resolved=True, authorized=True)
        for second in range(1, 182):
            await observe(second, connected=False, resolved=False, authorized=False)
        assert provider.command_count == 1 and provider.raw['level'] == 3
        for second in range(182, 227):
            await observe(second, connected=True, resolved=services_resolved, authorized=False)
        assert provider.command_count == 1
        for second in range(227, 257):
            await observe(second, connected=True, resolved=True, authorized=True)
        assert provider.command_count == 1
        for second in range(257, 263):
            await observe(second, connected=True, resolved=True, authorized=True)
        assert provider.command_count == 2 and provider.raw['level'] == 1
        assert [(run['scene'], run['steps'][0]['status']) for run in scenes.store.runs] == [
            ('away', 'confirmed'), ('arrive', 'confirmed'),
        ]
    finally:
        await scenes.close()
        await room.close()


@pytest.mark.asyncio
async def test_real_purifier_scene_uses_claim_preflight_and_readback_without_owner_bypass_on_manual(tmp_path):
    service, rt, provider, ticks = runtime(tmp_path)
    try:
        await connect(rt, ticks)
        bound = devices(service, rt, now=rt.utcnow)
        choice = next(row for row in bound.catalog()[0]['actions'] if row['action'] == 'power' and row['value'] is False)
        choice.pop('label')
        service.update_settings({'onboarding_completed': True})
        assert not rt.owner_allowed()
        assert await bound.dispatch(choice, can_send=lambda: True) == 'confirmed'
        assert provider.command_count == 1 and service.room.override_until is None
        assert service.room.receipt['status'] == 'confirmed'
        with pytest.raises(Exception): await rt.command('power', True, service.room.revision)
    finally: await rt.close()


@pytest.mark.asyncio
async def test_purifier_scene_manual_override_or_stale_binding_sends_nothing(tmp_path):
    service, rt, provider, ticks = runtime(tmp_path)
    try:
        await connect(rt, ticks)
        now = rt.utcnow()
        bound = devices(service, rt, now=now)
        choice = next(row for row in bound.catalog()[0]['actions'] if row['action'] == 'power')
        choice.pop('label')
        service.room.claim('power', False, revision=service.room.revision, generation=service.room.generation, now=now)
        assert await bound.dispatch(choice, can_send=lambda: True) == 'skipped_override'
        assert provider.command_count == 0
        service.room.override_until = None  # Synthetic time advancement for binding case.
        service.room.select(service.room.selected, revision=service.room.revision, generation=service.room.generation)
        assert await bound.dispatch(choice, can_send=lambda: True) == 'unavailable'
        with pytest.raises(ValueError): bound.bind([choice])
    finally: await rt.close()


@pytest.mark.asyncio
async def test_purifier_scene_revoked_in_real_preflight_never_sends(tmp_path):
    import httpx
    from luma.purifier_adapter import PurifierAdapter
    from test_purifier_adapter import Provider, BYPASS
    provider, permission = Provider(), [True]
    service, rt, _, ticks = runtime(tmp_path)
    revoke = [False]
    def handler(request):
        result = provider(request)
        if revoke[0] and request.url.path == BYPASS: permission[0] = False
        return result
    rt.factory = lambda saved=None, **kw: PurifierAdapter(saved, transport=httpx.MockTransport(handler), **kw)
    try:
        await connect(rt, ticks)
        bound = devices(service, rt, now=rt.utcnow())
        choice = next(row for row in bound.catalog()[0]['actions'] if row['action'] == 'power')
        choice.pop('label'); revoke[0] = True
        assert await bound.dispatch(choice, can_send=lambda: permission[0]) == 'unconfirmed'
        assert provider.command_count == 0 and service.room.receipt['status'] == 'not_sent'
    finally: await rt.close()


@pytest.mark.asyncio
async def test_denied_scene_does_not_discover_or_send_devices(tmp_path):
    service, rt, _, _ = runtime(tmp_path)
    bound = devices(service, rt)
    assert await bound.dispatch({'device': 'purifier'}, can_send=lambda: False) == 'not_sent'
    assert rt.adapter is None
