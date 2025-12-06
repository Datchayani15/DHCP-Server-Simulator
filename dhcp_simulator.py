import ipaddress, time
from datetime import datetime, timedelta

class DHCPServer:
    def __init__(self, start_ip='192.168.1.100', end_ip='192.168.1.200', lease_seconds=600):
        self.start_ip = ipaddress.IPv4Address(start_ip)
        self.end_ip = ipaddress.IPv4Address(end_ip)
        self.lease_seconds = lease_seconds
        self.pool = [str(ip) for ip in ipaddress.summarize_address_range(self.start_ip, self.end_ip)]
        # Note: summarize_address_range returns networks; we'll generate hosts instead
        self._generate_pool()
        self.leases = {}  # mac -> {ip, hostname, expiry, allocated_at}

    def _generate_pool(self):
        self.pool = []
        cur = int(self.start_ip)
        end = int(self.end_ip)
        while cur <= end:
            self.pool.append(str(ipaddress.IPv4Address(cur)))
            cur += 1

    def _cleanup_expired(self):
        now = datetime.utcnow().timestamp()
        expired = [mac for mac, info in self.leases.items() if info['expiry'] <= now]
        for mac in expired:
            del self.leases[mac]

    def request_lease(self, mac, hostname='unknown'):
        # Clean expired leases first
        self._cleanup_expired()
        # If MAC already has a lease, renew it
        if mac in self.leases:
            info = self.leases[mac]
            info['expiry'] = datetime.utcnow().timestamp() + self.lease_seconds
            info['hostname'] = hostname
            info['allocated_at'] = datetime.utcnow().timestamp()
            return info.copy()
        # Find a free IP
        used_ips = {info['ip'] for info in self.leases.values()}
        free_ip = None
        for ip in self.pool:
            if ip not in used_ips:
                free_ip = ip
                break
        if not free_ip:
            return {'error': 'No available IPs'}
        info = {
            'ip': free_ip,
            'hostname': hostname,
            'mac': mac,
            'allocated_at': datetime.utcnow().timestamp(),
            'expiry': datetime.utcnow().timestamp() + self.lease_seconds
        }
        self.leases[mac] = info
        return info.copy()

    def release_lease(self, mac):
        if mac in self.leases:
            del self.leases[mac]
            return True
        return False

    def get_leases(self):
        self._cleanup_expired()
        # Return sorted leases
        return {'leases': list(self.leases.values()), 'pool_count': len(self.pool)}
