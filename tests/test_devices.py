from fm1_controller.devices.fm1 import SimulatedFM1

def test_transport():
    device = SimulatedFM1("one", "Sloop")
    assert not device.playing
    device.transport(True)
    assert device.playing
    device.transport(False)
    assert not device.playing
