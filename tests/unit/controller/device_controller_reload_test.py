import unittest
from unittest import mock

from pulsemeeter.scripts import pmctl
from pulsemeeter.model.signal_model import SignalModel
from pulsemeeter.model.device_model import DeviceModel
from pulsemeeter.controller.device_controller import DeviceController


def _device(name, device_type='sink', device_class='hardware'):
    return DeviceModel(
        name=name, device_type=device_type, device_class=device_class, primary=False,
        channels=2, channel_list=['FL', 'FR'], selected_channels=[True, True],
    )


class FakeRepository:

    def __init__(self, devices):
        self.devices = devices

    def get_devices_by_type(self, device_type):
        return self.devices[device_type]

    def get_device(self, device_type, device_id):
        return self.devices[device_type][device_id]


class ReloadDevicesTest(unittest.TestCase):

    def setUp(self):
        self.available = set()
        mock.patch.object(pmctl, 'device_exists', side_effect=lambda name: name in self.available).start()
        mock.patch.object(
            pmctl, 'get_device_by_name',
            side_effect=lambda _type, name: mock.MagicMock() if name in self.available else None
        ).start()
        self.create_device = mock.patch.object(
            pmctl, 'create_device', side_effect=lambda _t, name, *_: self.available.add(name)
        ).start()
        mock.patch.object(pmctl, 'wait_for_ports', return_value=[]).start()
        mock.patch.object(DeviceModel, 'update_from_pa', return_value=False).start()
        self.addCleanup(mock.patch.stopall)

        self.headset = _device('headset')
        self.mic = _device('mic', device_type='source')
        self.virtual = _device('virtual', device_class='virtual')
        self.repository = FakeRepository({
            'a': {'1': self.headset},
            'hi': {'1': self.mic},
            'vi': {'1': self.virtual},
            'b': {},
        })

        self.controller = DeviceController.__new__(DeviceController)
        SignalModel.__init__(self.controller)
        self.controller.device_repository = self.repository
        self.reconnect = mock.patch.object(self.controller, 'reconnect').start()

    def test_reconnected_device_is_marked_present(self):
        self.headset.present = False
        self.available.update({'headset', 'mic', 'virtual'})
        self.controller.reload_devices()
        assert self.headset.present

    def test_missing_device_is_marked_absent(self):
        self.available.update({'mic', 'virtual'})
        self.controller.reload_devices()
        assert not self.headset.present
        assert self.mic.present

    def test_missing_virtual_device_is_recreated(self):
        self.available.update({'headset', 'mic'})
        self.controller.reload_devices()
        self.create_device.assert_called_once()
        assert self.virtual.present

    def test_hardware_failure_flag_is_cleared(self):
        self.mic.init_failed = True
        self.mic.init_error = 'gone'
        self.available.update({'headset', 'mic', 'virtual'})
        self.controller.reload_devices()
        assert not self.mic.init_failed
        assert self.mic.init_error == ''

    def test_inputs_are_reconnected(self):
        self.available.update({'headset', 'mic', 'virtual'})
        self.controller.reload_devices()
        assert sorted(call.args for call in self.reconnect.call_args_list) == [('hi', '1'), ('vi', '1')]

    def test_failing_reconnect_does_not_stop_the_others(self):
        self.available.update({'headset', 'mic', 'virtual'})
        self.reconnect.side_effect = [RuntimeError('boom'), None]
        self.controller.reload_devices()
        assert self.reconnect.call_count == 2
