# ipTIME 고정 IP 주소

위치 옮길 때마다 ipTIME 리셋 버튼을 누르고, ipTIME 설치도우미에서 현재
장소의 고정 IP 주소를 할당한다.

`PI_IP`로 바로 쓸 때는 아래처럼 선택한다.

```bash
source ./pi_ip_locations.sh
PI_IP="${PI_IP_220HO}" ./run_demo.sh
PI_IP="${PI_IP_SIHYEONJANG}" ./run_demo.sh
```

## 220호

- IP address: 113.198.84.249
- PI_IP: 113.198.84.249
- SN: 255.255.255.0
- GW: 113.198.84.254
- DNS: 113.198.74.100
- 보조 DNS: 209.248.252.2

## 시현장

- IP address: 223.194.146.28
- PI_IP: 223.194.146.28
- SN: 255.255.255.0
- GW: 223.194.146.254
- DNS: 113.198.74.100
- 보조 DNS: 203.248.252.2
