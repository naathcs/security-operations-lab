# TCP/IP and network lab

## Concepts to know
- **Encapsulation:** application data is carried by transport, internet and link layers.
- **TCP:** connection-oriented byte stream; three-way handshake SYN → SYN/ACK → ACK; sequence/acknowledgement numbers; retransmission and flow control.
- **UDP:** datagram transport without TCP's connection setup/reliability guarantees; used where low overhead or application-level handling is preferred.
- **IP:** logical addressing and routing between networks; IPv4 address and subnet mask/prefix; default gateway sends traffic beyond the local subnet.
- **DNS:** resolves names to records such as A/AAAA; a DNS failure can look like an application outage.
- **DHCP:** leases network configuration such as IP, subnet, gateway and DNS.
- **ARP (IPv4):** resolves a local-network IP address to a link-layer MAC address.
- **Ports:** identify transport-layer service endpoints; examples include DNS 53, HTTP 80, HTTPS 443, SSH 22. A port number alone does not prove which application is running.
- **TLS:** protects application traffic in transit; certificate, hostname and trust-chain problems can cause failures.

## macOS commands — inspect your own device/network
```bash
ifconfig
route -n get default
scutil --dns
networksetup -listallhardwareports
netstat -rn
arp -a
ping -c 4 1.1.1.1
nslookup example.com
dig example.com
curl -I https://example.com
traceroute example.com
```

## Exercise
1. Record your active interface, private IP, subnet/prefix if visible, default gateway and DNS resolvers.
2. Resolve `example.com` with `dig` and `nslookup`.
3. Ping the default gateway and a public IP; compare latency and loss.
4. Run `curl -I https://example.com`; inspect the HTTP status and headers.
5. Run `traceroute example.com`; explain that intermediate hops may not respond.
6. Write a fault-isolation decision tree for: no IP, gateway unreachable, IP reachable but DNS fails, DNS works but HTTPS fails.

## TCP connection investigation
Use `curl -v https://example.com` to observe name resolution, connection setup and TLS negotiation. Do not interpret the verbose output as proof that all network paths or applications are healthy.

## Packet analysis (optional)
Install Wireshark from its official site. Capture only traffic on your own device/network where you have permission. Start with a short capture of a DNS lookup and HTTPS connection. Identify DNS query/response and TCP SYN/SYN-ACK/ACK where visible. Do not decrypt or intercept other people's traffic.
