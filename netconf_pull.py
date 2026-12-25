import os
import xmltodict
from ncclient import manager

# Subtree filter based on the Cisco-IOS-XE-native YANG model
FILTER = """
<native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
  <hostname/>
  <banner/>
  <service/>
  <ip>
    <domain/>
  </ip>
  <ntp xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-ntp"/>
</native>
"""


def get_running_config():
    with manager.connect(
        host=os.environ["DEVICE_HOST"],
        port=int(os.environ.get("DEVICE_PORT", 830)),
        username=os.environ["DEVICE_USER"],
        password=os.environ["DEVICE_PASS"],
        hostkey_verify=False,
        allow_agent=False,
        look_for_keys=False,
        device_params={"name": "iosxe"},
        timeout=30,
    ) as m:
        reply = m.get_config(source="running", filter=("subtree", FILTER))
        data = xmltodict.parse(reply.xml)["rpc-reply"]["data"]
        return data.get("native", {}) if data else {}
