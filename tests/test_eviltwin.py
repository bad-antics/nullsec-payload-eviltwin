import unittest,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from nullsec_payload_eviltwin.core import EvilTwinDetector

class TestEvil(unittest.TestCase):
    def test_detect(self):
        d=EvilTwinDetector()
        nets=[{"ssid":"CafeWiFi","bssid":"AA:BB:CC:DD:EE:FF","encryption":"WPA2"},
              {"ssid":"CafeWiFi","bssid":"11:22:33:44:55:66","encryption":"Open"}]
        r=d.detect(nets)
        self.assertEqual(len(r["suspects"]),1)
    def test_clean(self):
        d=EvilTwinDetector()
        nets=[{"ssid":"Home","bssid":"AA:BB:CC:DD:EE:FF","encryption":"WPA2"}]
        r=d.detect(nets)
        self.assertEqual(len(r["suspects"]),0)

if __name__=="__main__": unittest.main()
