"""EvilTwin Engine"""
import json

class EvilTwinDetector:
    def detect(self,networks):
        """Detect potential evil twins from a list of networks"""
        ssid_map={}
        for net in networks:
            ssid=net.get("ssid","")
            if ssid not in ssid_map: ssid_map[ssid]=[]
            ssid_map[ssid].append(net)
        
        suspects=[]
        for ssid,nets in ssid_map.items():
            if len(nets)>1:
                bssids=[n.get("bssid") for n in nets]
                encryptions=[n.get("encryption") for n in nets]
                if len(set(encryptions))>1:
                    suspects.append({"ssid":ssid,"count":len(nets),"reason":"Mixed encryption","severity":"HIGH"})
                elif len(nets)>2:
                    suspects.append({"ssid":ssid,"count":len(nets),"reason":"Multiple APs","severity":"MEDIUM"})
        return {"suspects":suspects,"total_ssids":len(ssid_map)}
    
    def defense_tips(self):
        return ["Verify BSSID of known networks","Check certificate on captive portals",
                "Use VPN on public WiFi","Disable auto-connect","Monitor for deauth attacks before evil twin"]
